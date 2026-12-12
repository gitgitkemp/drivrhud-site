# drivrhud.com

Static site on GitHub Pages. The hand-made pages (`index.html`, `privacy/`, `support/`, `style.css`)
stay as they are; `generator/build.py` adds the guide pages in six languages, `sitemap.xml` and
`robots.txt`. GitHub Actions (`.github/workflows/site.yml`) builds and publishes on every push to
`main`, every Monday (new speed limit data) and by hand via Actions, Site, Run workflow.

Build locally (Python 3, no packages):

    python3 generator/build.py --out _site
    python3 -m http.server -d _site 8000

## Where things live

- `generator/config.py`: App Store id, campaign provider token (`PROVIDER_TOKEN`), `CAMERAS_LIVE`
  (set to `True` once Drivr 1.2 is in the App Store: removes the "coming in 1.2" notices and the
  app-language note on Spanish and Italian pages).
- `generator/features.py`: feature pages (lean angle, OBD2, HUD, 0-100 timer), per language.
- `generator/countries.py`: speed limit pages per country, local rules and FAQ per language.
- `generator/cameras.py`: speed camera and average speed check pages, only where legal
  (never Germany, Switzerland, Austria; Italy left out; France only danger zones).
- `generator/i18n.py`: interface strings, number and date formats, region names.
- `generator/data/manifests.json`: fallback copy of the drivr-limits manifests, used when the
  live manifests cannot be fetched. Refresh with `python3 generator/build.py --update-cache`.

Rules: no em or en dashes in any text (the build fails on them), no thin pages, write every
language by hand.
