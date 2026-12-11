#!/usr/bin/env python3
"""Build the KINETIKA public documentation site from one shared shell.

    python3 documentations/tools/build_docs.py

Outputs static HTML next to this folder's parent plus search-index.json,
sitemap.xml and robots.txt. Screenshots come from scripts/capture_docs.py.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHOTS = "assets/shots"

NAV = [
    ("index.html", "Overview"),
    ("features.html", "Features"),
    ("installation.html", "Manual"),
    ("content-studio.html", "Studio"),
    ("commerce.html", "Commerce"),
    ("licensing.html", "Licensing"),
    ("deployment.html", "Deployment"),
    ("reference.html", "Reference"),
]

FOOTER = {
    "Product": [("index.html", "Overview"), ("features.html", "Features"), ("reference.html", "Reference"), ("licensing.html", "Editions")],
    "Manual": [("installation.html", "Installation"), ("content-studio.html", "Content Studio"), ("commerce.html", "Commerce"), ("deployment.html", "Deployment")],
    "Dakidarts": [("https://dakidarts.com", "dakidarts.com"), ("https://demo-kinetika.dakidarts.com", "Live demo"), ("https://www.codester.com/", "Codester")],
}


def layout(slug, title, description, content, active=""):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if href == active else ""}>{label}</a>' for href, label in NAV
    )
    footer = "".join(
        f'<div><h3>{group}</h3>' + "".join(f'<a href="{href}">{label}</a>' for href, label in links) + "</div>"
        for group, links in FOOTER.items()
    )
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title} · KINETIKA Docs</title>
  <meta name="description" content="{description}">
  <meta name="theme-color" content="#08080A">
  <meta property="og:title" content="{title} · KINETIKA Docs">
  <meta property="og:description" content="{description}">
  <meta property="og:type" content="website">
  <meta property="og:image" content="{SHOTS}/public-home.jpg">
  <link rel="icon" type="image/svg+xml" href="../assets/favicon.svg">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Syne:wght@700;800&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="assets/docs.css">
</head>
<body>
  <header class="docs-topbar">
    <a class="docs-brand" href="index.html"><span>KIN</span>ETIKA <span style="font-family:var(--font-body);font-weight:400;font-size:.62rem;letter-spacing:.2em;color:var(--faint)">DOCS</span></a>
    <nav class="docs-nav" id="docs-nav" aria-label="Documentation">{nav}</nav>
    <div class="docs-top-actions">
      <span class="docs-version">v1.0.0</span>
      <button class="docs-search-btn" type="button" data-search-open aria-label="Search documentation"><span aria-hidden="true">⌕</span> Search <span class="kbd">⌘K</span></button>
      <a class="btn btn--solid btn--small" href="https://dakidarts.com/shop/kinetika" target="_blank" rel="noopener">Buy</a>
      <button class="docs-menu-btn" type="button" data-menu-toggle aria-label="Menu" aria-expanded="false">☰</button>
    </div>
  </header>
  {content}
  <footer class="docs-footer">
    <div class="shell">
      <div class="docs-footer__grid">
        <div>
          <a class="docs-brand" href="index.html"><span>KIN</span>ETIKA</a>
          <p style="color:var(--muted);font-size:.8rem;max-width:34ch;margin-top:.7rem">The manual for the KINETIKA studio platform: content, commerce, services, email and the Space console.</p>
          <p class="mono-label" style="margin-top:1rem">Independent design practice / Lagos + remote</p>
        </div>
        {footer}
      </div>
      <div class="docs-footer__bottom">
        <span>© <span data-year>2026</span> KINETIKA. All rights reserved.</span>
        <span>Built with Django. Documentation generated from the source tree.</span>
      </div>
    </div>
  </footer>
  <div class="lightbox" id="lightbox" role="dialog" aria-modal="true" aria-label="Screenshot preview">
    <button class="lightbox__close" type="button" data-lightbox-close aria-label="Close">✕ Close</button>
    <button class="lightbox__nav lightbox__nav--prev" type="button" data-lightbox-prev aria-label="Previous">←</button>
    <img src="" alt="">
    <button class="lightbox__nav lightbox__nav--next" type="button" data-lightbox-next aria-label="Next">→</button>
    <div class="lightbox__caption" data-lightbox-caption></div>
  </div>
  <div class="search-overlay" id="search-overlay" role="dialog" aria-modal="true" aria-label="Search documentation">
    <div class="search-panel">
      <div class="search-panel__head">
        <span aria-hidden="true">⌕</span>
        <input id="docs-search-input" type="search" placeholder="Search blocks, payments, licensing…" autocomplete="off" aria-label="Search documentation">
        <button class="btn btn--small" type="button" data-search-close>ESC</button>
      </div>
      <div class="search-results" id="docs-search-results"></div>
    </div>
  </div>
  <script src="assets/docs.js"></script>
</body>
</html>
"""


def shot(name, caption, size="wide"):
    cls = {"wide": "shot--wide", "full": "shot--full", "third": ""}[size]
    return f'<figure class="shot {cls}"><img src="{SHOTS}/{name}.jpg" alt="{caption}" loading="lazy"><figcaption>{caption}</figcaption><button type="button" data-lightbox="{SHOTS}/{name}.jpg" data-caption="{caption}" aria-label="Open {caption}"></button></figure>'


def section(index, eyebrow, title, intro, body, surface=False):
    return f"""
  <section class="docs-section{' docs-section--surface' if surface else ''}">
    <div class="shell">
      <div class="section-top">
        <div><span class="eyebrow">{eyebrow}</span><h2 style="margin-top:.8rem">{title}</h2></div>
        <div><span class="section-index">{index}</span><p>{intro}</p></div>
      </div>
      {body}
    </div>
  </section>"""


def tile(icon, title, text, num):
    return f'<div class="tile"><i class="bi {icon}" aria-hidden="true">{icon_glyph(icon)}</i><h3>{title}</h3><p>{text}</p><span class="num">{num}</span></div>'


def icon_glyph(icon):
    return {"bi-layout-three-columns": "▥", "bi-bag": "▣", "bi-briefcase": "◫", "bi-send": "↗", "bi-life-preserver": "◎", "bi-graph-up": "◨", "bi-images": "▤", "bi-patch-check": "◇", "bi-translate": "文"}.get(icon, "▪")


def manual_nav(active, groups):
    html = []
    for group, items in groups:
        html.append(f'<div class="group">{group}</div>')
        for href, label in items:
            html.append(f'<a href="{href}"{" class=\"is-active\"" if href == active else ""}>{label}</a>')
    return f'<nav class="manual-nav" aria-label="Manual">{"".join(html)}</nav>'


MANUAL_GROUPS = [
    ("Get started", [("installation.html", "Installation"), ("deployment.html", "Deployment")]),
    ("Build", [("content-studio.html", "Content Studio"), ("commerce.html", "Commerce"), ("reference.html", "Reference")]),
    ("Ship", [("licensing.html", "Licensing & editions"), ("features.html", "All features")]),
]

# ── Pages ─────────────────────────────────────────────────────────────────
HOME = f"""
<section class="docs-hero">
  <div class="shell">
    <span class="mono-label">KINETIKA · Documentation · v1.0.0</span>
    <div class="docs-hero__grid">
      <div>
        <h1>THE MANUAL<br>FOR <em>MOTION</em>.</h1>
        <p>Everything you need to install, run and customise the KINETIKA studio platform: the Content Studio, the shop, the services workspace, email, support, analytics and the Space console.</p>
        <div class="btn-row" style="margin-top:1.6rem">
          <a class="btn btn--solid" href="installation.html">Read the manual</a>
          <a class="btn btn--ghost" href="features.html">See every feature</a>
          <a class="btn btn--ghost" href="https://demo-kinetika.dakidarts.com" target="_blank" rel="noopener">Live demo ↗</a>
        </div>
      </div>
      <div class="docs-hero__aside">
        <div class="docs-hero__stat"><strong>40+</strong><span>Sections in the Studio</span></div>
        <div class="docs-hero__stat"><strong>6</strong><span>Languages wired</span></div>
        <div class="docs-hero__stat"><strong>3</strong><span>Editions: Dakidarts, Codester, Demo</span></div>
      </div>
    </div>
  </div>
  <span class="docs-hero__word" aria-hidden="true">DOCS</span>
</section>
{section("01", "Inside the product", "EVERYTHING, IN <em>ONE</em> PLACE.", "A visual CMS, a digital shop, a client pipeline, an email studio and the console that ties them together.", f'''
    <div class="grid grid--3">
      {tile("bi-layout-three-columns", "Content Studio", "A theme-editor style CMS: layers, live preview, inspector, drafts, revisions, locks and translation overrides.", "01")}
      {tile("bi-bag", "Commerce", "Digital products, carts, coupons, orders, Stripe / PayPal / Flutterwave webhooks and download entitlements.", "02")}
      {tile("bi-briefcase", "Services", "Inquiries, engagements, milestones, deliverables, proposals, invoices and a hiring pipeline.", "03")}
      {tile("bi-send", "Newsletter + Email Studio", "Lists, segments, campaign queueing, tracking pixels, SMTP and API providers with a WYSIWYG editor.", "04")}
      {tile("bi-life-preserver", "Support", "Contact inbox, tickets with SLA state, threaded replies and canned responses.", "05")}
      {tile("bi-graph-up", "Analytics", "Privacy-aware sessions, page views, events, searches and daily aggregates with dashboard charts.", "06")}
      {tile("bi-images", "Media library", "Folders, variants, thumbnails, usage registry and S3 + CloudFront storage.", "07")}
      {tile("bi-patch-check", "Licensing", "Dakidarts LicenseHub enforcement, Ed25519 certificates, Codester and read-only demo editions.", "08")}
      {tile("bi-translate", "Six languages", "English, French, Spanish, German, Portuguese and Arabic (RTL), manually translated with content overrides.", "09")}
    </div>
    <div class="shots" style="margin-top:1.2rem">
      {shot("space-studio", "Content Studio · layers, preview and inspector", "full")}
      {shot("space-overview", "Space console overview")}
      {shot("space-settings", "Settings · branding, theme, payments, integrations")}
      {shot("public-home", "The public site, rendered from the CMS")}
    </div>''', surface=True)}
{section("02", "Three ways to ship", "ONE CODEBASE. <em>THREE EDITIONS.</em>", "The same product with the licensing behaviour each channel needs.", '''
    <div class="editions">
      <div class="edition edition--featured">
        <span class="mono-label">Dakidarts</span>
        <h3>Direct</h3>
        <div class="price">LicenseHub</div>
        <ul><li>Enforced in production</li><li>No environment bypass</li><li>Activation from Space / License</li><li>Ed25519 certificate checks</li></ul>
        <a class="btn btn--solid" href="licensing.html">How licensing works</a>
      </div>
      <div class="edition">
        <span class="mono-label">Codester</span>
        <h3>Marketplace</h3>
        <div class="price">No hub</div>
        <ul><li>No LicenseHub dependency</li><li>Codester licence applies</li><li>Same full product</li><li>Self-contained archive</li></ul>
        <a class="btn btn--ghost" href="licensing.html">Editions compared</a>
      </div>
      <div class="edition">
        <span class="mono-label">Demo</span>
        <h3>Public preview</h3>
        <div class="price">Read-only</div>
        <ul><li>Writes disabled by middleware</li><li>Full content and Studio browsing</li><li>Deployed on the Dakidarts VPS</li><li>Buy link in the banner</li></ul>
        <a class="btn btn--ghost" href="https://demo-kinetika.dakidarts.com" target="_blank" rel="noopener">Open demo ↗</a>
      </div>
    </div>''')}
{section("03", "From zero to live", "FIVE <em>MOVES</em>.", "A working site is a short sequence, not a weekend of configuration.", '''
    <div class="steps">
      <div class="step"><span class="num">01</span><div><h3>Install the dependencies</h3><p>Python 3.11–3.14, a virtual environment and the requirements file.</p></div><code>pip install -r requirements.txt</code></div>
      <div class="step"><span class="num">02</span><div><h3>Migrate and seed</h3><p>The seed command creates the studio content, media, CMS pages and template parts.</p></div><code>migrate &amp;&amp; seed_site</code></div>
      <div class="step"><span class="num">03</span><div><h3>Create the owner</h3><p>Email-first sign-in. Staff roles unlock Space.</p></div><code>createsuperuser</code></div>
      <div class="step"><span class="num">04</span><div><h3>Configure the outside world</h3><p>Payments, email, S3 and social sign-in live in Space → Settings.</p></div><code>/space/settings/</code></div>
      <div class="step"><span class="num">05</span><div><h3>Compose and publish</h3><p>Open the Studio, rearrange sections, then publish. The public site reads the published snapshot.</p></div><code>/space/pages/</code></div>
    </div>
    <div class="callout"><strong>Already have the archive?</strong> Unzip it, run the five steps above, then read <a href="deployment.html" style="color:var(--acid)">Deployment</a> for gunicorn, nginx and TLS.</div>''', surface=True)}
{section("04", "The surfaces", "LOOK BEFORE YOU <em>BUILD</em>.", "Real screenshots from this source tree. Every captured surface refreshes with scripts/capture_docs.py.", f'''
    <div class="shots">
      {shot("public-projects", "Project archive")}
      {shot("public-product", "Shop archive")}
      {shot("public-journal", "Journal")}
      {shot("space-pages", "Space · pages")}
      {shot("space-media", "Space · media library")}
      {shot("space-email-studio", "Email Studio", "wide")}
      {shot("space-analytics", "Analytics")}
      {shot("space-orders", "Orders")}
    </div>''')}
"""

FEATURES = f"""
<section class="page-hero"><div class="shell"><div class="crumbs"><a href="index.html">Docs</a> / Features</div><span class="eyebrow">The whole product</span><h1>EVERY SYSTEM, <em>WIRED</em>.</h1><p>No mock-ups and no dead ends: every surface below is backed by a model, a service, a view and tests in this source tree.</p></div></section>
{section("01", "Content", "A CMS THAT FEELS LIKE A <em>TOOL</em>.", "The editor follows the theme-editor model: layers, canvas, inspector, topbar.", f'''
    <div class="grid grid--2">
      <div class="tile"><h3>Block registry</h3><p>40+ section types defined once in Python and rendered from templates. The inspector is generated from the same schema.</p></div>
      <div class="tile"><h3>Draft → publish snapshots</h3><p>Editing never leaks to the public site. Publishing copies the document, writes a revision and updates the live page.</p></div>
    </div>
    <div class="shots" style="margin-top:1rem">
      {shot("space-studio", "Content Studio", "full")}
      {shot("space-pages", "Page management")}
      {shot("space-settings", "Branding and theme tokens")}
    </div>''', surface=True)}
{section("02", "Commerce", "SELL FILES, NOT <em>PROMISES</em>.", "Cart to webhook to download.", f'''
    <div class="grid grid--3">
      <div class="tile"><h3>Checkout</h3><p>Session carts, coupons, tax, order snapshots and three payment providers.</p></div>
      <div class="tile"><h3>Webhooks</h3><p>Stripe HMAC, PayPal verification, Flutterwave v4 signatures. Events are stored once.</p></div>
      <div class="tile"><h3>Downloads</h3><p>Tokenised entitlements with limits, expiry, logs and refund deactivation.</p></div>
    </div>
    <div class="shots" style="margin-top:1rem">{shot("public-product", "Shop archive")}{shot("space-orders", "Orders in Space")}</div>''')}
{section("03", "Business", "THE STUDIO <em>BEHIND</em> THE SITE.", "Services, email and support in the same console.", f'''
    <div class="grid grid--2">
      <div class="tile"><i aria-hidden="true">◫</i><h3>Services workspace</h3><p>Inquiries, engagements, milestones, deliverables, proposals, invoices, contracts and hiring pipelines.</p></div>
      <div class="tile"><i aria-hidden="true">↗</i><h3>Email Studio</h3><p>WYSIWYG editing, merge tags, device previews, campaign queueing and open/click tracking.</p></div>
      <div class="tile"><i aria-hidden="true">◎</i><h3>Support desk</h3><p>Contact inbox, numbered tickets, threaded messages, internal notes and canned responses.</p></div>
      <div class="tile"><i aria-hidden="true">◨</i><h3>Analytics</h3><p>Hashed-IP sessions, page views, events, search terms and retention pruning.</p></div>
    </div>
    <div class="shots" style="margin-top:1rem">{shot("space-email-studio", "Email Studio", "full")}{shot("space-analytics", "Analytics")}</div>''', surface=True)}
{section("04", "Platform", "BORING WHERE IT <em>COUNTS</em>.", "Security, storage and the boring parts done properly.", '''
    <div class="grid grid--3">
      <div class="tile"><h3>UUID4 everywhere</h3><p>Opaque dashboard URLs and no integer IDs in the API.</p></div>
      <div class="tile"><h3>Encrypted credentials</h3><p>Dashboard-entered secrets are encrypted with a key derived from SECRET_KEY.</p></div>
      <div class="tile"><h3>Dark + light</h3><p>Both themes are token-driven for the public site and Space.</p></div>
      <div class="tile"><h3>Six languages</h3><p>en / fr / es / de / pt / ar with RTL support and manual translations.</p></div>
      <div class="tile"><h3>Media + CDN</h3><p>Local in development, S3 + CloudFront in production, private files kept private.</p></div>
      <div class="tile"><h3>Tested</h3><p>409 automated tests (397 unit/integration + 12 browser E2E) across CMS, commerce, webhooks, licensing, permissions and public pages.</p></div>
    </div>''')}
"""

INSTALLATION = f"""
<div class="shell manual">
  {manual_nav("installation.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Installation</h2>
    <p>KINETIKA needs Python 3.11 to 3.14 and no build tooling. SQLite is the default database; PostgreSQL is one environment variable away.</p>
    <h3>1. Create the environment</h3>
    <pre><code>python3 -m venv .venv
.venv/bin/pip install -r requirements.txt</code></pre>
    <h3>2. Migrate and seed</h3>
    <pre><code>.venv/bin/python manage.py migrate
.venv/bin/python manage.py seed_site</code></pre>
    <p>The seed is idempotent: media, studio projects, services, products, journal posts, testimonials, FAQs, menus, CMS pages and header/footer template parts. Use <code>--refresh</code> to rebuild page sections and <code>--demo</code> to add a sample order and subscribers.</p>
    <h3>3. Create the owner</h3>
    <pre><code>.venv/bin/python manage.py createsuperuser</code></pre>
    <p>The email is the login. Staff roles unlock Space; customers get the account area.</p>
    <h3>4. Run</h3>
    <pre><code>.venv/bin/python manage.py runserver 8000</code></pre>
    <p>Site at <code>/</code>, console at <code>/space/</code>, sign-in at <code>/accounts/login/</code>.</p>
    <div class="callout"><strong>First boot without seed data?</strong> The site shows a welcome page and Space still works. Seed later at any time.</div>
    <h3>Tests</h3>
    <pre><code>.venv/bin/python manage.py test tests</code></pre>
    <p>Next: <a href="deployment.html">Deployment</a> for the production layout.</p>
  </div>
</div>
"""

CONTENT_STUDIO = f"""
<div class="shell manual">
  {manual_nav("content-studio.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Content Studio</h2>
    <p>A visual editor for every public page. It is a Shopify-style theme editor: <strong>layers</strong> on the left, a <strong>live canvas</strong> in the middle, an <strong>inspector</strong> on the right and controls on the top bar.</p>
    <figure class="shot shot--full" style="margin:1rem 0"><img src="{SHOTS}/space-studio.jpg" alt="Content Studio with layers, live preview and inspector" loading="lazy"><figcaption>Content Studio · layers, preview, inspector</figcaption><button type="button" data-lightbox="{SHOTS}/space-studio.jpg" data-caption="Content Studio" aria-label="Open screenshot"></button></figure>
    <h3>Core concepts</h3>
    <ul>
      <li><strong>Page</strong> – standard, home, archive, detail, contact, legal, utility or template part.</li>
      <li><strong>Block</strong> – one section instance with field data and per-language overrides.</li>
      <li><strong>Draft</strong> – the block rows the editor works on.</li>
      <li><strong>Published snapshot</strong> – what the public site reads.</li>
      <li><strong>Revision</strong> – a restorable snapshot created on publish.</li>
      <li><strong>Lock</strong> – advisory: another editor is warned instead of overwriting.</li>
      <li><strong>Preset</strong> – a saved section configuration.</li>
    </ul>
    <h3>Editor features</h3>
    <ul>
      <li>Add sections from the library or the visual section picker with live thumbnails.</li>
      <li>Drag to reorder, move, duplicate, hide or delete layers.</li>
      <li>Desktop / tablet / mobile device preview, click a section in the canvas to select it.</li>
      <li>Autosave with optimistic versions; a conflict banner appears if another tab saved first.</li>
      <li>Undo/redo, publish, discard draft, duplicate page and revision restore.</li>
      <li>Per-field translations with a language selector.</li>
      <li>Media picker with search, pagination and upload.</li>
      <li>Keyboard: ⌘/Ctrl+S save, ⌘/Ctrl+Z undo, ⌘/Ctrl+Shift+Z redo, Esc close.</li>
    </ul>
    <h3>Template parts</h3>
    <p>Header, footer and announcement bars are CMS pages with <code>kind="part"</code>. Edit them in the same Studio; the public layout renders them and caches the HTML until a block changes.</p>
    <h3>Publishing</h3>
    <p>Publishing snapshots the document, creates a revision and marks the page live. The public URL keeps serving the previous snapshot while you keep editing the draft.</p>
    <h3>API</h3>
    <p>The editor talks to <code>/space/api/cms/</code>: document, draft save, publish, discard, revisions, restore, lock, duplicate, media and presets. Full shapes are in the internal <code>docs/api.md</code>.</p>
  </div>
</div>
"""

COMMERCE = f"""
<div class="shell manual">
  {manual_nav("commerce.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Commerce</h2>
    <p>KINETIKA sells digital files: source kits, templates and type. The flow is cart → checkout → provider → signed webhook → download entitlement → receipt email.</p>
    <figure class="shot shot--wide" style="margin:1rem 0"><img src="{SHOTS}/public-product.jpg" alt="Shop archive" loading="lazy"><figcaption>Shop archive rendered from the CMS</figcaption><button type="button" data-lightbox="{SHOTS}/public-product.jpg" data-caption="Shop archive" aria-label="Open screenshot"></button></figure>
    <h3>Payment providers</h3>
    <table><thead><tr><th>Provider</th><th>Flow</th><th>Webhook verification</th></tr></thead><tbody>
      <tr><td>Stripe</td><td>Checkout Session</td><td><code>Stripe-Signature</code> HMAC-SHA256</td></tr>
      <tr><td>PayPal</td><td>Orders v2 + capture</td><td><code>/v1/notifications/verify-webhook-signature</code></td></tr>
      <tr><td>Flutterwave v4</td><td>OAuth2 + order / standard checkout</td><td><code>flutterwave-signature</code> or <code>verif-hash</code></td></tr>
    </tbody></table>
    <p>Credentials are entered in Space → Settings → Payments and encrypted. Endpoints: <code>/webhooks/stripe/</code>, <code>/webhooks/paypal/</code>, <code>/webhooks/flutterwave/</code>.</p>
    <h3>Orders</h3>
    <p>Order numbers look like <code>KIN-2026-00001</code>. Totals are snapshotted (subtotal, discount, tax, total). <code>mark_paid()</code> is atomic and idempotent: it issues entitlements, increments sales and coupon usage once, and sends the receipt.</p>
    <h3>Downloads</h3>
    <p>Each order item gets a UUID-tokenised entitlement with a limit, optional expiry and a log of every download. Refunds deactivate entitlements.</p>
    <h3>Coupons, reviews, wishlists</h3>
    <p>Percent/fixed/free coupons with windows and limits; moderated reviews that recalculate the product rating; per-user wishlists.</p>
    <div class="callout"><strong>Development:</strong> with <code>DEBUG=true</code> the checkout offers a clearly labelled sandbox provider that marks the order paid without an external call.</div>
  </div>
</div>
"""

LICENSING = f"""
<div class="shell manual">
  {manual_nav("licensing.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Licensing and editions</h2>
    <p>One codebase, three editions. The edition marker in <code>config/edition.py</code> is rewritten by <code>scripts/build_distribution.py</code>; no feature gate is hardcoded anywhere else.</p>
    <table><thead><tr><th>Edition</th><th>Licensing</th><th>Use</th></tr></thead><tbody>
      <tr><td>Dakidarts</td><td>LicenseHub enforced</td><td>Direct sales on dakidarts.com</td></tr>
      <tr><td>Codester</td><td>No LicenseHub</td><td>Codester marketplace</td></tr>
      <tr><td>Demo</td><td>Read-only</td><td>Public preview on the Dakidarts VPS</td></tr>
    </tbody></table>
    <h3>Dakidarts enforcement</h3>
    <ul>
      <li>In production the edition forces enforcement on. No environment variable or dashboard switch can disable it.</li>
      <li>Without a valid license every write returns 402 (JSON for AJAX, a license page otherwise). Reads stay open so the owner can sign in and activate.</li>
      <li>Activation happens in Space → License against <code>https://dakidarts.com/api/licensing/v1</code>.</li>
      <li>The hub returns an Ed25519-signed certificate; KINETIKA verifies the signature locally before trusting the payload.</li>
      <li>A seven-day offline grace window applies after a successful validation.</li>
    </ul>
    <div class="callout callout--warn"><strong>No easy bypass:</strong> there is no settings toggle and no install wizard option. The check is server-side on every write. As with any sold source, determined code edits are a legal matter, not a UI one.</div>
    <h3>Codester</h3>
    <p>The Codester archive reports the Codester edition, so LicenseHub middleware and the license page enforce nothing. The marketplace licence still applies to the buyer.</p>
    <h3>Demo</h3>
    <p>Demo edition + <code>KINETIKA_ENV=demo</code> enables read-only middleware: every write is refused except sign-in/out and language switching. The Space banner links to the purchase page.</p>
    <h3>Building archives</h3>
    <pre><code>.venv/bin/python scripts/build_distribution.py --edition dakidarts
.venv/bin/python scripts/build_distribution.py --edition codester
.venv/bin/python scripts/build_distribution.py --edition demo --skip-tests</code></pre>
  </div>
</div>
"""

DEPLOYMENT = f"""
<div class="shell manual">
  {manual_nav("deployment.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Deployment</h2>
    <p>The demo and these docs live on the shared Dakidarts VPS beside ZephAI and Perfumz.</p>
    <table><thead><tr><th>Surface</th><th>Value</th></tr></thead><tbody>
      <tr><td>App directory</td><td><code>/home/dakid/djapps/kinetika</code></td></tr>
      <tr><td>Gunicorn</td><td><code>127.0.0.1:8063</code></td></tr>
      <tr><td>Demo</td><td>https://demo-kinetika.dakidarts.com</td></tr>
      <tr><td>Docs</td><td>https://kinetika.dakidarts.com</td></tr>
    </tbody></table>
    <h3>Release the demo</h3>
    <pre><code>./deploy/demo/release.sh</code></pre>
    <p>Tests → demo distribution → rsync → migrate → seed → collectstatic → restart. Set <code>SKIP_TESTS=1</code> only when you mean it.</p>
    <h3>Server pieces</h3>
    <ul>
      <li><code>deploy/gunicorn.service</code> – systemd unit, three workers.</li>
      <li><code>deploy/nginx.conf</code> – demo proxy and docs static server with TLS.</li>
      <li><code>deploy/kinetika-scheduler.timer</code> – drains campaign email and prunes analytics every five minutes.</li>
      <li><code>deploy/healthcheck.sh</code> – probes <code>/healthz</code>.</li>
    </ul>
    <h3>Production checklist</h3>
    <ul>
      <li><code>DJANGO_DEBUG=false</code>, a long random <code>DJANGO_SECRET_KEY</code>, real hosts and CSRF origins.</li>
      <li>HTTPS + secure cookies; PostgreSQL for busy shops.</li>
      <li>Email provider tested; payment webhooks pointed at your domain.</li>
      <li>Backups for database, media and <code>SECRET_KEY</code>.</li>
    </ul>
  </div>
</div>
"""

REFERENCE = f"""
<div class="shell manual">
  {manual_nav("reference.html", MANUAL_GROUPS)}
  <div class="prose">
    <h2>Reference</h2>
    <h3>Block categories</h3>
    <table><thead><tr><th>Category</th><th>Blocks</th></tr></thead><tbody>
      <tr><td>Opening</td><td>hero-home, marquee, page-hero</td></tr>
      <tr><td>Editorial</td><td>about-intro, stats-strip, process-grid, timeline, faq, testimonial, clients-strip, rich-text, quote</td></tr>
      <tr><td>Media</td><td>gallery, image-full, lenticular, embed</td></tr>
      <tr><td>Collections</td><td>collection-grid, collection-matrix, taxonomy-hero, related-grid</td></tr>
      <tr><td>Detail templates</td><td>detail-hero, detail-body, detail-gallery, author-card, article-aside, next-project</td></tr>
      <tr><td>Commerce</td><td>product-gallery, product-buy-box, product-reviews</td></tr>
      <tr><td>Forms</td><td>contact-form, contact-panel, newsletter-signup</td></tr>
      <tr><td>CTA / system</td><td>cta-band, button-row, banner-slot, site-logo, menu-links, social-links, announcement, spacer, site-header, site-footer</td></tr>
    </tbody></table>
    <h3>Space surfaces</h3>
    <p>Overview, Analytics, Pages, Projects, Services, Products, Journal, Comments, Media, Categories, Tags, Menus, Redirects, Orders, Downloads, Coupons, Reviews, Customers, Webhooks, Inquiries, Engagements, Proposals, Invoices, Job openings/applications, Subscribers, Lists, Segments, Campaigns, Email templates, Email providers, Banners, Notifications, Inbox, Tickets, Canned responses, Users &amp; roles, Settings, License, Audit log, Health.</p>
    <h3>Editor API</h3>
    <table><thead><tr><th>Endpoint</th><th>Purpose</th></tr></thead><tbody>
      <tr><td><code>GET pages/&lt;uuid&gt;/document/</code></td><td>Load page + blocks + version</td></tr>
      <tr><td><code>POST pages/&lt;uuid&gt;/draft/</code></td><td>Save draft; 409 on stale version</td></tr>
      <tr><td><code>POST pages/&lt;uuid&gt;/publish/</code></td><td>Snapshot, revision, live</td></tr>
      <tr><td><code>POST pages/&lt;uuid&gt;/discard/</code></td><td>Restore last published</td></tr>
      <tr><td><code>GET pages/&lt;uuid&gt;/revisions/</code></td><td>History list</td></tr>
      <tr><td><code>POST .../revisions/&lt;uuid&gt;/restore/</code></td><td>Restore into draft</td></tr>
      <tr><td><code>POST pages/&lt;uuid&gt;/lock/</code></td><td>Acquire / release</td></tr>
      <tr><td><code>GET/POST media/</code></td><td>Library list / upload</td></tr>
    </tbody></table>
    <h3>Stack</h3>
    <p>Django 5.2 · SQLite or PostgreSQL · Bootstrap 5 + Bootstrap Icons for Space chrome · allauth (social, MFA) · Pillow · requests · whitenoise · cryptography · Django Storages / boto3 for S3.</p>
  </div>
</div>
"""

NOT_FOUND = """
<section class="page-hero"><div class="shell"><div class="crumbs"><a href="index.html">Docs</a> / 404</div><h1>OFF THE <em>GRID</em>.</h1><p>That page is not part of this cut.</p><div class="btn-row" style="margin-top:1.4rem"><a class="btn btn--solid" href="index.html">Back to the overview</a><a class="btn btn--ghost" href="features.html">See the features</a></div></div></section>
"""

PAGES = [
    ("index.html", "Overview", "The KINETIKA studio platform manual: Content Studio, commerce, services, email, support, analytics and licensing.", HOME, "index.html"),
    ("features.html", "Features", "Every system in KINETIKA: the visual CMS, digital shop, services workspace, Email Studio, support desk, analytics and licensing.", FEATURES, "features.html"),
    ("installation.html", "Installation", "Install KINETIKA: requirements, virtual environment, migrations, seed data and the first owner account.", INSTALLATION, "installation.html"),
    ("content-studio.html", "Content Studio", "How the KINETIKA visual CMS works: pages, blocks, drafts, publishing, template parts, translations and the editor API.", CONTENT_STUDIO, "content-studio.html"),
    ("commerce.html", "Commerce", "KINETIKA commerce: products, cart, checkout, Stripe, PayPal, Flutterwave v4 webhooks, downloads and reviews.", COMMERCE, "commerce.html"),
    ("licensing.html", "Licensing", "KINETIKA editions: Dakidarts LicenseHub enforcement, Codester marketplace and the read-only demo.", LICENSING, "licensing.html"),
    ("deployment.html", "Deployment", "Deploy KINETIKA on the Dakidarts VPS: gunicorn 8063, nginx, demo and documentation hosts, scheduler and production checklist.", DEPLOYMENT, "deployment.html"),
    ("reference.html", "Reference", "KINETIKA reference: block categories, Space surfaces, editor API endpoints and the technology stack.", REFERENCE, "reference.html"),
    ("404.html", "Not found", "The page you were looking for is not part of this documentation cut.", NOT_FOUND, ""),
]

SITEMAP_URLS = [page for page in PAGES if page[0] != "404.html"]


def search_entries(slug, html):
    text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text).strip()
    return {"title": dict((p[0], p[1]) for p in PAGES).get(slug, slug), "url": slug, "text": text[:420]}


def main():
    for slug, title, description, content, active in PAGES:
        (ROOT / slug).write_text(layout(slug, title, description, content, active), encoding="utf-8")
        print("wrote", slug)
    index = []
    for slug, title, description, content, active in PAGES:
        if slug == "404.html":
            continue
        text = re.sub(r"<[^>]+>", " ", content)
        text = re.sub(r"\s+", " ", text).strip()
        for match in re.finditer(r"(Content Studio|Commerce|Services|Licensing|Deployment|Analytics|Support|Newsletter|Media|Payments|Webhooks|Templates|Blocks)", text):
            start = max(0, match.start() - 80)
            index.append({"title": title, "url": slug, "text": text[start:start + 260]})
            break
        index.append({"title": title, "url": slug, "text": text[:260]})
    for heading in re.findall(r"<h3>(.*?)</h3>", " ".join(page[3] for page in PAGES), flags=re.S):
        clean = re.sub(r"<[^>]+>", "", heading).strip()
        if clean:
            index.append({"title": clean, "url": "index.html", "text": clean})
    (ROOT / "search-index.json").write_text(json.dumps(index, ensure_ascii=False, indent=1))
    urls = "".join(f"<url><loc>https://kinetika.dakidarts.com/{slug if slug != 'index.html' else ''}</loc></url>" for slug, *_ in SITEMAP_URLS)
    (ROOT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>')
    (ROOT / "robots.txt").write_text("User-agent: *\nAllow: /\n\nSitemap: https://kinetika.dakidarts.com/sitemap.xml\n")
    print("wrote search-index.json, sitemap.xml, robots.txt")


if __name__ == "__main__":
    main()
