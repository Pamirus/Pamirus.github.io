# Pamirus.github.io

My personal site and the web pages of my apps, served by GitHub Pages at https://pamirus.github.io/.

- `index.html`, `tr/index.html` and `404.html` are written by `home/render.py`; the texts are in that script, the style
  and pictures in `home/`. The small working interface on the first screen is `home/panel.js`. The Station Shift picture and video come from `station-shift/img/video/`.
- `cv/`: my CV. The PDF is the same page printed from a browser (A4, no headers and footers).
- `station-shift/`: Station Shift's website and wiki. These pages are generated from the game itself
  (its rules, texts and map) and published by its `tools/publish_site.sh`; edit the game, not these files.
- `netce-site/`: Netçe's landing page, privacy policy, terms and support page (Turkish, English under `en/`).
  Rendered from the app's own repository and published by its `scripts/publish-site.sh`.
- `pamir-tales/`: Pamir Tales. The landing page and the legal and support pages (Turkish, English under `en/`), the web
  version of the app (`web/`) and the editor panel (`panel/`), all built in the app's own repository and published by its
  `scripts/publish-site.sh` and `scripts/deploy-web.sh`.
- `post-bot/`: a note that this trial has ended; its two addresses are kept so that old links still work.

The typeface is Barlow, under the SIL Open Font License (`home/fonts/OFL.txt`). The cat photo is by W.carter (CC0).
