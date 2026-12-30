# Pamirus.github.io

My personal site and the web pages of my apps, served by GitHub Pages at https://pamirus.github.io/.

- `index.html`, `tr/index.html`, `404.html` and `sitemap.xml` (every page of the site that search engines may show; run
  it again when a page is added) are written by `home/render.py`; the texts are in that script, the style
  and pictures in `home/`. The small working interface on the first screen is `home/panel.js`, the lines behind it `home/signal.js`, the light and dark choice `home/theme.js`. The Station Shift picture and video come from `station-shift/img/video/`.
- `cv/cv-en.md` and `cv/cv-tr.md`: my CV in English and Turkish. Only these two are edited: a workflow
  (`.github/workflows/cv.yml`) then writes the pages (`cv/`, `tr/cv/`) and prints their PDFs with `cv/render.py`. By hand:
  `python3 cv/render.py --pdf`.
- `station-shift/`: Station Shift's website and wiki. These pages are generated from the game itself
  (its rules, texts and map) and published by its `tools/publish_site.sh`; edit the game, not these files.
- `netce-site/`: Netçe's landing page, privacy policy, terms and support page (Turkish, English under `en/`).
  Rendered from the app's own repository and published by its `scripts/publish-site.sh`.
- `pamir-tales/`: Pamir Tales, one site with one header: the introduction for visitors, the app itself (`web/`) for whoever
  is signed in, the legal and support pages (Turkish, English under `en/`) and the editor panel (`panel/`). All of it is
  built in the app's own repository, from the app's own texts and colours, and published by its
  `scripts/publish-site.sh` and `scripts/deploy-web.sh`.

The typeface is Geist, under the SIL Open Font License (`home/fonts/OFL.txt`). The cat photo is by W.carter (CC0).
