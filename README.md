# KINETIKA Documentation Site

Public documentation for KINETIKA, served at https://kinetika.dakidarts.com.
This folder is an independent git repository from the application.

- `tools/build_docs.py` generates every HTML page, `search-index.json`,
  `sitemap.xml` and `robots.txt` from one shared shell.
- `assets/shots/` holds the captured screenshots.
- `assets/docs.css` / `assets/docs.js` are the design system and interactions
  (lightbox, search, mobile nav).

## Refresh screenshots

From the application root, with the seeded database:

```sh
.venv/bin/python scripts/capture_docs.py
python3 documentations/tools/build_docs.py
```

`capture_docs.py` starts a local server, signs in as the seeded owner and
rewrites every screenshot. Run it whenever a captured surface changes.

## Preview locally

```sh
cd documentations && python3 -m http.server 4180
```

No build dependency is required to serve the generated files.
