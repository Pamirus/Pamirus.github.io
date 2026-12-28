#!/usr/bin/env python3
"""Writes the CV pages from cv-en.md and cv-tr.md.

    python3 cv/render.py          cv/index.html and tr/cv/index.html
    python3 cv/render.py --pdf    and both PDFs, printed from the pages with Chrome

GitHub runs it by itself when one of the two files changes (.github/workflows/cv.yml).
Chrome is looked for in the usual places, or named in the variable CHROME.
"""

import functools
import hashlib
import html
import http.server
import os
import re
import shutil
import subprocess
import sys
import tempfile
import threading
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "home"))
from theme import theme_button, theme_script  # noqa: E402

SITE = "https://pamirus.github.io/"
PAGES = {
    "en": {
        "path": "cv/", "up": "../", "home": "../", "pdf": "pamir-fescioglu-cv.pdf", "other": ("../tr/cv/", "tr", "Türkçe"),
        "title": "CV of {name}", "description": "CV of {name}, electrical and electronics engineer working in C++ and Qt.",
        "short": "Electrical and electronics engineer working in C++ and Qt.",
        "to_home": "Home", "back": "Back to the home page", "get": "Download the PDF",
    },
    "tr": {
        "path": "tr/cv/", "up": "../../", "home": "../", "pdf": "pamir-fescioglu-cv-tr.pdf", "other": ("../../cv/", "en", "English"),
        "title": "{name}, CV", "description": "{name}'nun özgeçmişi: C++ ve Qt ile çalışan elektrik-elektronik mühendisi.",
        "short": "C++ ve Qt ile çalışan elektrik-elektronik mühendisi.",
        "to_home": "Ana sayfa", "back": "Ana sayfaya dön", "get": "PDF'i indir",
    },
}


# ---------- Markdown, as much of it as a CV needs ----------

def inline(text):
    """Links, **bold**, *italic* and `code`. Everything else is shown as it is written."""
    kept = []

    def keep(markup):
        kept.append(markup)
        return f"\0{len(kept) - 1}\0"

    def link(m):
        href = m[2]
        if re.match(r"[a-z][\w+.-]*:", href, re.I) and not re.match(r"(https?|mailto|tel):", href, re.I):
            return m[0]
        return keep(f'<a href="{html.escape(html.unescape(href))}">') + m[1] + keep("</a>")

    text = html.escape(text, quote=False)
    text = re.sub(r"\\([\\`*_\[\]()#+.!|<>-])", lambda m: keep(m[1]), text)
    text = re.sub(r"`([^`]+)`", lambda m: keep(f"<code>{m[1]}</code>"), text)
    text = re.sub(r"\[([^\]]+)\]\(([^()\s]+)\)", link, text)
    text = re.sub(r"(?<![\w/\"=])(https?://[^\s<\0]*[^\s<\0.,;:!?)])", lambda m: keep(f'<a href="{html.escape(html.unescape(m[1]))}">') + m[1] + keep("</a>"), text)
    text = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(\S(?:[^*]*?\S)?)\*(?![\w*])", r"<em>\1</em>", text)
    while "\0" in text:
        text = re.sub(r"\0(\d+)\0", lambda m: kept[int(m[1])], text)
    return text


def contact(item):
    """An address or a number written plainly becomes a link."""
    if re.fullmatch(r"[\w.+-]+@[\w-]+(\.[\w-]+)+", item):
        return f'<a href="mailto:{item}">{item}</a>'
    if re.fullmatch(r"\+?[\d\s()/-]{7,}", item):
        return f'<a href="tel:{re.sub(r"[^+0-9]", "", item)}">{html.escape(item)}</a>'
    return inline(item)


def blocks(text):
    """The file as (kind, content): heading 1 to 6, list, paragraph."""
    text = re.sub(r"<!--.*?-->", "", text.replace("\r\n", "\n").lstrip("\ufeff"), flags=re.S)
    kind, held = None, []

    def done():
        nonlocal kind, held
        block, kind, held = (kind, held), None, []
        return [block] if block[1] else []

    for line in text.split("\n"):
        heading = re.match(r"(#{1,6})\s+(.*?)\s*#*\s*$", line)
        item = re.match(r"\s*[-*+]\s+(.*)", line)
        if not line.strip():
            # A blank line ends a paragraph; between two items of a list it means nothing.
            if kind != "list":
                yield from done()
        elif heading:
            yield from done()
            yield len(heading[1]), heading[2]
        elif item:
            if kind != "list":
                yield from done()
            kind = "list"
            held.append(item[1].strip())
        elif kind == "list" and line[0] in " \t":
            held[-1] += " " + line.strip()
        else:
            if kind != "text":
                yield from done()
            kind = "text"
            held.append(line.strip())
    yield from done()


def listing(items):
    pairs = [re.fullmatch(r"\*\*(.+?):?\*\*:?\s*(.*)", i) for i in items]
    if all(pairs):
        rows = "\n".join(f"<div><dt>{inline(p[1])}</dt><dd>{inline(p[2])}</dd></div>" for p in pairs)
        return f'<dl class="skills">\n{rows}\n</dl>'
    codes = [re.fullmatch(r"([A-ZÇĞİÖŞÜ]{2,5}\s?\d{3,4})\s+(.+)", i) for i in items]
    if all(codes):
        rows = "\n".join(f"<li><span>{c[1]}</span> {inline(c[2])}</li>" for c in codes)
        return f'<ul class="courses">\n{rows}\n</ul>'
    return "<ul>\n" + "\n".join(f"<li>{inline(i)}</li>" for i in items) + "\n</ul>"


def paragraph(lines):
    text = " ".join(lines)
    small = re.fullmatch(r"\*([^*].*[^*])\*", text)
    if small and "*" not in small[1]:
        return f'<p class="with">{inline(small[1])}</p>'
    label = re.fullmatch(r"\*\*([^*]+)\*\*", text)
    if label:
        return f'<p class="label">{inline(label[1])}</p>'
    return f"<p>{inline(text)}</p>"


def read(path):
    """The name, the lines under it, and the sections."""
    name, top, sections, in_post = None, [], [], False

    def close():
        nonlocal in_post
        if in_post:
            sections[-1].append("</article>")
        in_post = False

    for kind, body in blocks(path.read_text(encoding="utf-8")):
        if name is None:
            if kind != 1:
                sys.exit(f"{path.name}: the first line has to be the name, written as '# Name'")
            name = inline(body)
        elif kind == 2:
            close()
            sections.append([f"<h2>{inline(body)}</h2>"])
        elif kind in (1, 3, 4, 5, 6):
            close()
            if not sections:
                sections.append([])
            title, _, side = (s.strip() for s in body.partition("|"))
            when = ' class="when"' if re.search(r"\b(19|20)\d\d\b", side) else ""
            side = f"<p{when}>{inline(side)}</p>" if side else ""
            sections[-1].append(f'<article class="post">\n<header><h3>{inline(title)}</h3>{side}</header>')
            in_post = True
        elif not sections and kind == "list":
            links = "".join(f"<span>{contact(i)}</span>" if "<a " not in contact(i) else contact(i) for i in body)
            top.append(f'<p class="contact">{links}</p>')
        elif not sections and not any("contact" in t for t in top):
            top.append(paragraph(body))
        else:
            if not sections:
                sections.append([])
            sections[-1].append(listing(body) if kind == "list" else paragraph(body))
    if name is None:
        sys.exit(f"{path.name}: the file is empty")
    close()
    return name, top, sections


# ---------- The pages ----------

def version(name):
    return hashlib.sha1((ROOT / name).read_bytes()).hexdigest()[:8]


def page(lang):
    p, up = PAGES[lang], PAGES[lang]["up"]
    name, top, sections = read(ROOT / f"cv/cv-{lang}.md")
    title, description = (html.escape(p[k].format(name=html.unescape(re.sub("<[^>]+>", "", name)))) for k in ("title", "description"))
    other = p["other"]
    body = "\n\n".join("<section>\n" + "\n".join(s) + "\n</section>" for s in sections)
    lines = "\n".join(top)
    return f"""<!doctype html>
<!-- Written by cv/render.py from cv/cv-{lang}.md: edit that file. -->
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="author" content="{html.escape(html.unescape(re.sub("<[^>]+>", "", name)))}">
<meta name="theme-color" content="#124f98">
<link rel="canonical" href="{SITE}{p["path"]}">
<link rel="alternate" hreflang="en" href="{SITE}cv/">
<link rel="alternate" hreflang="tr" href="{SITE}tr/cv/">
<meta property="og:type" content="profile">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{html.escape(p["short"])}">
<meta property="og:url" content="{SITE}{p["path"]}">
<meta property="og:image" content="{SITE}home/img/og.jpg">
<link rel="icon" href="{up}favicon.ico?v=3" sizes="32x32">
<link rel="icon" href="{up}favicon.svg?v=3" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png?v=3">
{theme_script(up)}
<link rel="stylesheet" href="{up}home/home.css?v={version("home/home.css")}">
<link rel="stylesheet" href="{up}cv/cv.css?v={version("cv/cv.css")}">
</head>
<body>
<header class="top-bar"><div class="in">
<nav class="top"><a href="{p["home"]}">{p["to_home"]}</a><span><a href="{other[0]}" hreflang="{other[1]}" lang="{other[1]}">{other[2]}</a><a href="{p["pdf"]}">{p["get"]}</a>{theme_button(lang)}</span></nav>
<h1>{name}</h1>
{lines}
</div></header>

<main class="wrap"><div class="sheet">

{body}

</div></main>
<footer class="band end screen"><div class="in" style="max-width:900px"><p><a href="{p["home"]}">{p["back"]}</a></p><p><a href="{p["pdf"]}">{p["get"]}</a></p></div></footer>
</body>
</html>
"""


# ---------- The PDFs ----------

def chrome():
    names = [os.environ.get("CHROME"), "google-chrome", "google-chrome-stable", "chromium", "chrome",
             "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"]
    found = next((shutil.which(n) for n in names if n and shutil.which(n)), None)
    return found or sys.exit("Chrome was not found: name it in the variable CHROME")


def pdf():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
    threading.Thread(target=server.serve_forever, daemon=True).start()
    browser = chrome()
    for p in PAGES.values():
        with tempfile.TemporaryDirectory() as folder:
            made = Path(folder) / "cv.pdf"
            subprocess.run([browser, "--headless", "--disable-gpu", "--no-first-run", f"--user-data-dir={folder}/profile",
                            "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--print-to-pdf={made}",
                            f"http://127.0.0.1:{server.server_port}/{p['path']}"],
                           check=True, timeout=90, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            if not made.read_bytes().startswith(b"%PDF"):
                sys.exit("Chrome did not write a PDF")
            shutil.copyfile(made, ROOT / p["path"] / p["pdf"])
        print("printed", p["path"] + p["pdf"])
    server.shutdown()


def main():
    for lang, p in PAGES.items():
        (ROOT / p["path"] / "index.html").write_text(page(lang), encoding="utf-8")
        print("wrote", p["path"] + "index.html")
    if "--pdf" in sys.argv[1:]:
        pdf()


if __name__ == "__main__":
    main()
