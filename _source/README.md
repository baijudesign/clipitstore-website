# Clipit Store website (static, for GitHub Pages)

- `../website/` is the finished site. Upload everything inside it to the GitHub repo root.
- To change prices, product text or Malayalam copy: edit `build.py`, then run `python3 build.py`.
- `prepare_assets.py` was run once to pull photos and fonts out of the old demo file. To add a new product, put its photos in `website/assets/img/products/<slug>-1.webp ...` (plus `-sm.webp` 300px thumbnails and a `-1.jpg` cover) and add an entry to `PRODUCTS` in build.py.
- Orders: every Buy Now opens WhatsApp (917994016295) with product, size, quantity, total and page link.
- Preview artifact: https://claude.ai/artifact/TvR4vKxdDnKHZXRMLhF3Ja
- Ebook sales page (`/ebook/`): edit and run `landing_ebook.py`; refresh its book pictures with `ebook_shots.py`. `STATUS` switches between "soon" (tell me when ready) and "live" (buy).
