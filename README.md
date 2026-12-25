# Clipit Store website

Static website for Clipit Store (custom photo fridge magnets, badges and keychains), hosted on GitHub Pages.

- Live: https://clipitstore.in
- Orders go to WhatsApp; there is no cart or payment gateway.
- Prices and text (English + Malayalam) are edited in `_source/build.py`, `articles.py` (gift guides) and `seo_content.py` (product page details). Then `OUT=. python3 _source/build.py` regenerates the pages. English is at `/`, Malayalam at `/ml/`.
- Preview locally with `python3 -m http.server` (links start with `/`).
