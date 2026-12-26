<div align="center">

<img src="assets/favicon.svg" alt="KINETIKA" width="72" height="72">

# KINETIKA Documentation

**The manual for the KINETIKA studio platform: Content Studio, commerce, services, Email and Banner Studio, media, support and licensing.**

[![Django](https://img.shields.io/badge/Django-5.2-092E20?logo=django&logoColor=white)](https://www.djangoproject.com/)
[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Docs](https://img.shields.io/badge/docs-kinetika.dakidarts.com-D0FF00?style=flat-square)](https://kinetika.dakidarts.com)
[![Editions](https://img.shields.io/badge/editions-Dakidarts%20%C2%B7%20Codester%20%C2%B7%20Demo-FF9E5E?style=flat-square)](https://dakidarts.com)
[![Status](https://img.shields.io/badge/status-shipping-success?style=flat-square)]()

**Live manual:** [kinetika.dakidarts.com](https://kinetika.dakidarts.com) · **Demo:** [demo-kinetika.dakidarts.com](https://demo-kinetika.dakidarts.com) · **Shop:** [dakidarts.com](https://dakidarts.com)

</div>

---

## What this repository is

This is the **public documentation site** for KINETIKA, the portfolio, shop and studio platform built by [Dakidarts](https://dakidarts.com). It is a completely static site: one Python generator writes every HTML page, the search index, the sitemap and robots.txt from a single shared shell.

It is an independent repository from the application itself. The Django product lives in its own private repository; the manual you are reading is what ships to buyers and to the live documentation domain.

## Highlights

- **Content Studio manual** - pages, blocks, drafts and publishing, template parts, translations, the editor API, the **SEO rail** (canonical, sitemap/search, localized SEO) and the **Theme rail**.
- **Email & Banner Studio** - the block-based WYSIWYG email editor, 20+ starter templates, system email overrides, media picker, merge tags, popup/video banners and styled template previews.
- **Media library** - uploaded variants (thumb/card/large), folders, the rich detail drawer, usage links, activity, trash and restore, **runtime S3 + CloudFront settings**, sync and **CDN-only** deployments.
- **Commerce** - products, cart, checkout, Stripe / PayPal / Flutterwave, webhooks, downloads, refunds, coupons, the billing portal and the redesigned customer account area.
- **Licensing & editions** - Dakidarts LicenseHub enforcement, the Codester edition and the read-only demo.
- **Deployment** - the Dakidarts VPS layout, gunicorn on 8063, nginx hosts and the scheduler.

## Screenshots

| Space overview | Content Studio |
| --- | --- |
| [<img src="assets/shots/space-overview.jpg" alt="Space overview" width="420">](index.html) | [<img src="assets/shots/space-studio.jpg" alt="Content Studio" width="420">](content-studio.html) |

| Email Studio | Media library |
| --- | --- |
| [<img src="assets/shots/space-email-studio.jpg" alt="Email Studio" width="420">](email-studio.html) | [<img src="assets/shots/space-media.jpg" alt="Media library" width="420">](media-library.html) |

| Public home | Shop detail |
| --- | --- |
| [<img src="assets/shots/public-home.jpg" alt="Public home" width="420">](index.html) | [<img src="assets/shots/public-product.jpg" alt="Shop product" width="420">](commerce.html) |

| Banner Studio | Storage settings |
| --- | --- |
| [<img src="assets/shots/space-banner-studio.jpg" alt="Banner Studio" width="420">](email-studio.html) | [<img src="assets/shots/space-storage.jpg" alt="Storage settings" width="420">](media-library.html) |

| Email templates | Account area |
| --- | --- |
| [<img src="assets/shots/space-email-templates.jpg" alt="Email templates gallery" width="420">](email-studio.html) | [<img src="assets/shots/account.jpg" alt="Account area" width="420">](commerce.html) |

The full gallery lives on the [documentation home page](index.html).

## Site map

| Page | What it covers |
| --- | --- |
| [index.html](index.html) | Overview, the tour and the screenshot gallery |
| [features.html](features.html) | Every system in the product |
| [installation.html](installation.html) | Requirements, first run and seed data |
| [content-studio.html](content-studio.html) | The visual CMS, blocks, publishing, SEO panel |
| [email-studio.html](email-studio.html) | Email Studio, Banner Studio, system emails |
| [media-library.html](media-library.html) | Media, the drawer, S3, CloudFront, CDN-only |
| [commerce.html](commerce.html) | Shop, payments, webhooks, downloads, account |
| [licensing.html](licensing.html) | Editions and licence enforcement |
| [deployment.html](deployment.html) | Production layout and checklist |
| [reference.html](reference.html) | Block categories, Space surfaces, API, stack |

## Working on the docs

Everything is generated from ``tools/build_docs.py``. Edit that file, never the generated HTML.

```sh
# rebuild every page, search-index.json, sitemap.xml and robots.txt
python3 tools/build_docs.py

# preview locally
python3 -m http.server 4180
# then open http://127.0.0.1:4180
```

Refresh screenshots from the application repository (seeded database and Playwright installed):

```sh
../.venv/bin/python ../scripts/capture_docs.py
python3 tools/build_docs.py
```

## Repository layout

```
assets/
  docs.css          design system for the docs site
  docs.js           search, lightbox, mobile navigation
  favicon.svg       brand mark
  shots/            captured product screenshots
tools/build_docs.py generator: content, pages, sitemap, search index
*.html              generated pages (do not edit by hand)
search-index.json   generated search index
sitemap.xml         generated sitemap
robots.txt          generated robots file
```

## Conventions

- Static output only: no framework, no build step to serve.
- Design language: onyx, silver, acid yellow and soft orange; no dot motifs, no one-corner borders.
- Accessible by default: one ``<main>`` landmark, a skip link, labelled navigation and keyboard-friendly search and lightbox.
- Every page is generated from the shared shell so navigation and metadata never drift.
- Internal links and anchors must resolve; check them after every content change.

## License

The KINETIKA product is licensed commercially by [Dakidarts](https://dakidarts.com). This documentation and its assets are © Dakidarts. See [licensing.html](licensing.html) for the editions.

<div align="center"><sub>Built in the studio · <a href="https://dakidarts.com">dakidarts.com</a></sub></div>
