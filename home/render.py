#!/usr/bin/env python3
"""Writes the home page (index.html in English, tr/index.html in Turkish) and 404.html.

    python3 home/render.py

The texts are in TEXT below, one dictionary per language. The CV (cv/index.html)
is written by hand; its PDF is that page printed from a browser (A4, no headers).
"""

import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pamirus.github.io/"
GITHUB = "https://github.com/Pamirus"
LINKEDIN = "https://www.linkedin.com/in/zekipamir"
TALES_WEB = False  # True once pamir-tales/web/ is published

TEXT = {
    "en": {
        "title": "Pamir Fesçioğlu",
        "description": "C++ and Qt engineer in Istanbul: projects, CV and phone apps.",
        "skip": "Skip to the content",
        "nav": [("#projects", "Projects"), ("#cv", "CV"), ("#apps", "Apps")],
        "other": ("tr/", "tr", "Türkçe"),
        "lead": "I am a software engineer in Istanbul. I write desktop software in C++ and Qt that controls devices, "
                "draws live data and talks over the network.",
        "also": "Outside work I make <a href=\"#apps\">phone apps</a> and <a href=\"#station-shift\">a game</a>.",
        "see": "C++ projects",
        "projects": "C++ and Qt projects",
        "code": "Code on GitHub",
        "gcs_title": "A ground control station for drones",
        "gcs_1": "The station shows the aircraft's attitude, battery, link and position while it flies. You draw a "
                 "mission or a survey pattern on the map, upload it and watch it being flown. Flights can be recorded "
                 "and replayed.",
        "gcs_2": "The aircraft is a simulator that runs as a separate program. The two talk over UDP with a binary "
                 "protocol of my own: CRC checks, sequence numbers, and commands that are sent again until they are "
                 "acknowledged. The tests also run it with 30% of the packets dropped.",
        "gcs_3": "Networking has its own thread; the interface only receives decoded packets.",
        "gcs_alt": "mini-gcs during a simulated flight: mission list on the left, the route on the map, an artificial "
                   "horizon and battery, link and speed readouts on the right.",
        "px_title": "Photo filters, rewritten and measured in twelve stages",
        "px_1": "It starts as plain C with <code>malloc</code> and <code>free</code> and arrives at C++20 with "
                "concepts, ranges and threads. Every stage has a git tag, tests and a benchmark on the same "
                "3840 × 2160 photo.",
        "px_2": "The <a href=\"https://github.com/Pamirus/pixelforge/blob/main/docs/summary.md\">write-up</a> also "
                "lists the guesses that turned out wrong.",
        "px_gain": "How much faster some of the variants ran, on an Apple A18 Pro",
        "px_rows": [("Brightness in 8-bit arithmetic", "3.6×", 3.6), ("Blur on six threads", "2.8×", 2.8),
                    ("Histogram with counters per thread", "2.6×", 2.6), ("Grayscale on planar pixels", "2.4×", 2.4)],
        "px_but": "And one that went the other way: atomic counters made the histogram up to 16 times slower.",
        "px_alt": "One photo of a cat in five slanted strips: the original, grayscale, negative, threshold and edges.",
        "px_cap": "One photo through pixelforge's own filters: original, grayscale, negative, threshold, edges. "
                  "Photo by W.carter, CC0.",
        "js_title": "A job scheduler for the command line",
        "js_1": "Jobs wait in a thread-safe priority queue. Two worker threads take them in order and run them side by "
                "side, and you can list, follow and cancel jobs meanwhile.",
        "js_2": "Inside: a mutex and a condition variable around the queue, implementations hidden with PIMPL, and one "
                "class per command.",
        "fb_title": "Flappy Bird in Qt Widgets",
        "fb_1": "A clone of the arcade game, drawn with <code>QGraphicsScene</code>. I made the textures myself.",
        "fb_video": "Watch it on YouTube",
        "fb_alt": ("The bird flying between two green pipes.", "The game over screen after the bird hit a pipe."),
        "cv": "CV",
        "cv_1": "I studied electrical and electronics engineering and have worked in C++ and Qt since 2022. I am also "
                "doing a master's in electronics engineering at Gebze Technical University; most of my courses are on "
                "image and signal processing.",
        "cv_read": "Read the CV",
        "cv_pdf": "Download the PDF",
        "cv_rows": [("2024 – today", "Engineer, C++ and Qt", "Desktop software that controls and monitors field equipment"),
                    ("2022 – 2023", "Software engineer, C++ and Qt", "Enterprise VoIP desk phones, on Linux"),
                    ("2024 – today", "MSc, electronics engineering", "Gebze Technical University"),
                    ("2018 – 2022", "BSc, electrical and electronics engineering", "Zonguldak Bülent Ecevit University")],
        "apps": "Apps",
        "apps_1": "I make and publish these on my own, outside work.",
        "ss_1": "A crew game for phones. You and your friends keep a station running for one 25-minute shift, in orbit or "
                "under the sea. The hull wears thin, the wiring fails, and nothing gets fixed unless somebody goes and "
                "fixes it.",
        "ss_2": "It is an early prototype, played on iPhones through TestFlight.",
        "sea_alt": "The game's world: a drowned city's towers above the sea and a lit station under it.",
        "ss_go": "Visit Station Shift",
        "ss_href": "station-shift/",
        "ss_alt": "Station Shift gameplay: a crew member works in the station's botanics room, with the buttons for the "
                  "next tasks at the right.",
        "nc_1": "A study timer that knows your exam date. The hours you studied, your streak and the days left end up on "
                "one card that you can share.",
        "nc_alt": "Netçe's first screen: days left to the exam, today's study time and the last seven days (in Turkish).",
        "nc_alt2": "The day's card in Netçe: three hours of study, a five-day streak and the days left (in Turkish).",
        "pt_1": "Stories, poems and essays written under pen names. A human editor reads every one before it is "
                "published.",
        "pt_alt": "Pamir Tales: the list of new stories and poems (in Turkish).",
        "pt_alt2": "A poem open for reading in Pamir Tales (in Turkish).",
        "store": "App Store",
        "about": "About the app",
        "web": "Read on the web",
        "nc_href": "netce-site/en/",
        "pt_href": "pamir-tales/en/",
        "store_url": "https://apps.apple.com/app/id",
        "foot": "Pamir Fesçioğlu, Istanbul. This site sets no cookies and has no trackers.",
        "source": "Source of this site",
    },
    "tr": {
        "title": "Pamir Fesçioğlu",
        "description": "İstanbul'da C++ ve Qt mühendisi: projeler, CV ve telefon uygulamaları.",
        "skip": "İçeriğe geç",
        "nav": [("#projects", "Projeler"), ("#cv", "CV"), ("#apps", "Uygulamalar")],
        "other": ("../", "en", "English"),
        "lead": "İstanbul'da yaşayan bir yazılım mühendisiyim. C++ ve Qt ile cihazları kontrol eden, canlı veriyi ekrana "
                "çizen, ağ üzerinden haberleşen masaüstü yazılımları geliştiriyorum.",
        "also": "İş dışında <a href=\"#apps\">telefon uygulamaları</a> ve <a href=\"#station-shift\">bir oyun</a> yapıyorum.",
        "see": "C++ projeleri",
        "projects": "C++ ve Qt projeleri",
        "code": "Kod GitHub'da",
        "gcs_title": "İHA'lar için yer kontrol istasyonu",
        "gcs_1": "İstasyon, uçuş sırasında aracın yönelimini, bataryasını, bağlantısını ve konumunu gösterir. Haritada bir "
                 "görev ya da tarama rotası çizilir, araca yüklenir, uçuş canlı izlenir. Uçuşlar kaydedilip yeniden "
                 "oynatılabilir.",
        "gcs_2": "Araç, ayrı bir program olarak çalışan bir simülatör. İkisi UDP üzerinden kendi yazdığım ikili bir "
                 "protokolle haberleşiyor: CRC denetimi, sıra numaraları ve onay gelene kadar yeniden gönderilen "
                 "komutlar. Testler bunu paketlerin %30'u düşerken de çalıştırıyor.",
        "gcs_3": "Ağ kendi thread'inde çalışıyor; arayüz yalnız çözülmüş paketleri alıyor.",
        "gcs_alt": "mini-gcs, simülasyon uçuşu sırasında: solda görev listesi, ortada haritadaki rota, sağda yapay ufuk ile "
                   "batarya, bağlantı ve hız göstergeleri.",
        "px_title": "On iki aşamada yeniden yazılıp ölçülen fotoğraf filtreleri",
        "px_1": "<code>malloc</code> ve <code>free</code> kullanan düz C ile başlıyor; concept, range ve thread "
                "kullanan C++20'ye varıyor. Her aşamanın bir git etiketi, testleri ve aynı 3840 × 2160 fotoğraf "
                "üzerinde bir ölçümü var.",
        "px_2": "<a href=\"https://github.com/Pamirus/pixelforge/blob/main/docs/summary.md\">Sonuç yazısında</a> yanlış "
                "çıkan tahminlerim de duruyor.",
        "px_gain": "Denenen sürümlerden bazıları kaç kat hızlandı (Apple A18 Pro)",
        "px_rows": [("8 bit aritmetikle parlaklık", "3,6 kat", 3.6), ("Altı thread ile bulanıklaştırma", "2,8 kat", 2.8),
                    ("Thread başına sayaçla histogram", "2,6 kat", 2.6), ("Düzlemsel pikselle gri tonlama", "2,4 kat", 2.4)],
        "px_but": "Tersi de var: atomik sayaçlar histogramı 16 kata kadar yavaşlattı.",
        "px_alt": "Bir kedi fotoğrafı beş eğik şerit hâlinde: özgün hâli, gri tonlama, negatif, eşikleme ve kenarlar.",
        "px_cap": "Tek fotoğraf, pixelforge'un kendi filtreleriyle: özgün hâli, gri tonlama, negatif, eşikleme, kenarlar. "
                  "Fotoğraf: W.carter, CC0.",
        "js_title": "Komut satırı için iş zamanlayıcı",
        "js_1": "İşler, thread güvenli bir öncelik kuyruğunda bekler. İki işçi thread bunları sırayla alıp yan yana "
                "çalıştırır; bu sırada işler listelenebilir, izlenebilir, iptal edilebilir.",
        "js_2": "İçinde: kuyruğun çevresinde mutex ve condition variable, PIMPL ile gizlenen gerçeklemeler ve her komut "
                "için ayrı bir sınıf.",
        "fb_title": "Qt Widgets ile Flappy Bird",
        "fb_1": "Klasik oyunun <code>QGraphicsScene</code> ile çizilen bir kopyası. Görsellerini kendim yaptım.",
        "fb_video": "YouTube'da izle",
        "fb_alt": ("Kuş iki yeşil borunun arasında uçuyor.", "Kuş boruya çarptıktan sonra oyun bitti ekranı."),
        "cv": "CV",
        "cv_1": "Elektrik-elektronik mühendisliği okudum, 2022'den beri C++ ve Qt ile çalışıyorum. Bir yandan Gebze Teknik "
                "Üniversitesi'nde elektronik mühendisliği yüksek lisansı yapıyorum; derslerimin çoğu görüntü ve sinyal "
                "işleme üzerine.",
        "cv_read": "CV'yi oku (İngilizce)",
        "cv_pdf": "PDF'i indir",
        "cv_rows": [("2024 – bugün", "Mühendis, C++ ve Qt", "Saha cihazlarını kontrol eden ve izleyen masaüstü yazılımları"),
                    ("2022 – 2023", "Yazılım mühendisi, C++ ve Qt", "Linux üzerinde kurumsal VoIP masa telefonları"),
                    ("2024 – bugün", "Yüksek lisans, elektronik mühendisliği", "Gebze Teknik Üniversitesi"),
                    ("2018 – 2022", "Lisans, elektrik-elektronik mühendisliği", "Zonguldak Bülent Ecevit Üniversitesi")],
        "apps": "Uygulamalar",
        "apps_1": "Bunları iş dışında, tek başıma yapıp yayımlıyorum.",
        "ss_1": "Telefonlar için bir mürettebat oyunu. Arkadaşlarınla bir istasyonu 25 dakikalık bir vardiya boyunca ayakta "
                "tutuyorsun; istasyon yörüngede ya da denizin altında. Gövde incelir, kablolar bozulur ve biri gidip "
                "düzeltmedikçe hiçbir şey düzelmez.",
        "ss_2": "Erken bir prototip; iPhone'larda TestFlight ile oynanıyor.",
        "sea_alt": "Oyunun dünyası: suların üstünde kalan bir şehrin kuleleri, denizin altında ışıkları yanan bir istasyon.",
        "ss_go": "Station Shift'in sitesi",
        "ss_href": "../station-shift/tr/",
        "ss_alt": "Station Shift'ten oynanış: istasyonun botanik odasında çalışan bir mürettebat üyesi, sağda sıradaki "
                  "işlerin düğmeleri.",
        "nc_1": "Sınav tarihini bilen çalışma sayacı. Çalıştığın süre, serin ve sınava kalan gün, paylaşabileceğin tek bir "
                "kartta toplanır.",
        "nc_alt": "Netçe'nin ilk ekranı: sınava kalan gün, bugünkü çalışma süresi ve son yedi gün.",
        "nc_alt2": "Netçe'de günün kartı: üç saat çalışma, beş günlük seri ve sınava kalan gün.",
        "pt_1": "Mahlasla yazılan hikâyeler, şiirler ve denemeler. Her birini yayımlanmadan önce bir editör okur.",
        "pt_alt": "Pamir Tales: yeni hikâyelerin ve şiirlerin listesi.",
        "pt_alt2": "Pamir Tales'te okumak için açılmış bir şiir.",
        "store": "App Store",
        "about": "Uygulamayı tanı",
        "web": "Web'de oku",
        "nc_href": "../netce-site/",
        "pt_href": "../pamir-tales/",
        "store_url": "https://apps.apple.com/tr/app/id",
        "foot": "Pamir Fesçioğlu, İstanbul. Bu sitede çerez ve izleyici yok.",
        "source": "Bu sitenin kaynağı",
    },
}


def dial():
    """The two drawings of the attitude indicator: the part that turns with the horizon and the part that does not."""
    lines = []
    for deg in (5, 10, 15, 20):
        y = deg * 7.4
        half = 52 if deg % 10 == 0 else 26
        for sign in (-1, 1):
            lines.append(f'<path d="M{-half} {sign * y:.0f}H{half}"/>')
            if deg % 10 == 0:
                lines += [f'<text x="{side * (half + 16)}" y="{sign * y + 5:.0f}">{deg}</text>' for side in (-1, 1)]
    turning = (
        '<svg class="dial turn" viewBox="-250 -250 500 500"><g fill="none" stroke="#fff" stroke-width="2.6">'
        + "".join(p for p in lines if p.startswith("<path"))
        + '</g><g fill="#fff" font-size="14" font-weight="500" text-anchor="middle">'
        + "".join(t for t in lines if t.startswith("<text"))
        + '</g><path fill="#fff" d="M0 -203l-10 17h20z"/></svg>'
    )
    ticks = []
    for deg in (-60, -45, -30, -20, -10, 0, 10, 20, 30, 45, 60):
        a = math.radians(deg)
        long = 24 if abs(deg) in (0, 30, 60) else 14
        x1, y1 = 208 * math.sin(a), -208 * math.cos(a)
        x2, y2 = (208 + long) * math.sin(a), -(208 + long) * math.cos(a)
        ticks.append(f"M{x1:.1f} {y1:.1f}L{x2:.1f} {y2:.1f}")
    a = math.radians(60)
    arc = f"M{-208 * math.sin(a):.1f} {-208 * math.cos(a):.1f}A208 208 0 0 1 {208 * math.sin(a):.1f} {-208 * math.cos(a):.1f}"
    fixed = (
        f'<svg class="dial" viewBox="-250 -250 500 500" fill="none" stroke-linecap="round" stroke-linejoin="round">'
        f'<path stroke="#fff" stroke-width="2.6" d="{arc}{"".join(ticks)}"/>'
        '<g stroke="#14202e" stroke-width="13"><path d="M-172 0h92l24 22M172 0H80L56 22"/></g>'
        '<g stroke="#ffc21a" stroke-width="7"><path d="M-172 0h92l24 22M172 0H80L56 22"/></g>'
        '<circle r="8" fill="#ffc21a" stroke="#14202e" stroke-width="3"/></svg>'
    )
    return turning + fixed


SCRIPT = """<script>
{
  // The horizon leans a little towards the pointer.
  const view = document.querySelector('.view');
  if (matchMedia('(hover:hover) and (prefers-reduced-motion:no-preference)').matches)
    addEventListener('pointermove', e => view.style.setProperty('--bank', (e.clientX / innerWidth * 18 - 17).toFixed(1) + 'deg'), { passive: true });
  // The game's video plays only while it is on screen, and never for people who prefer less motion.
  const film = document.querySelector('video.film');
  if (film && matchMedia('(prefers-reduced-motion:no-preference)').matches)
    new IntersectionObserver(([it]) => it.isIntersecting ? film.play().catch(() => {}) : film.pause(), { threshold: .4 }).observe(film);
}
</script>"""


def head(lang, t, path, up):
    url = SITE + path
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
<meta name="theme-color" content="#0b3568">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}">
<link rel="alternate" hreflang="tr" href="{SITE}tr/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="profile">
<meta property="og:title" content="{t["title"]}">
<meta property="og:description" content="{t["description"]}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}home/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{up}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{up}apple-touch-icon.png">
<link rel="preload" href="{up}home/fonts/barlow-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}home/home.css">
</head>"""


def job(kind, name, title, body, tools, links, picture):
    links = "".join(f'<a href="{href}">{label}</a>' for href, label in links)
    return f"""<article class="job {kind}">
<figure class="pic">{picture}</figure>
<div class="say"><p class="name">{name}</p><h3>{title}</h3>{body[0]}</div>
<div class="say">{body[1]}<p class="tools">{tools}</p><p class="links">{links}</p></div>
</article>""" if kind == "a" else f"""<article class="job {kind}">
<div class="pic">{picture}</div>
<div class="say"><p class="name">{name}</p><h3>{title}</h3>{body[0]}{body[1]}<p class="tools">{tools}</p><p class="links">{links}</p></div>
</article>"""


TERMINAL = """<b>&gt; add backup 3 high</b>
Job backup added.
<b>&gt; add cleanup 2 low</b>
Job cleanup added.
<b>&gt; start</b>
Scheduler started with workers.

<i>[Worker 1]</i> Started Job 1 (backup)
<i>[Worker 2]</i> Started Job 2 (cleanup)
<b>&gt; list</b>

ID    NAME           PRIORITY  STATUS
-------------------------------------------
1     backup         HIGH      RUNNING
2     cleanup        LOW       RUNNING"""


def page(lang):
    t = TEXT[lang]
    up = "" if lang == "en" else "../"
    img = up + "home/img/"
    nav = "".join(f'<a href="{href}">{label}</a>' for href, label in t["nav"])
    other = t["other"]
    top = max(row[2] for row in t["px_rows"])
    gains = "".join(
        f'<div style="--w:{value / top * 100:.0f}%"><dt>{label}</dt><dd>{shown}</dd></div>' for label, shown, value in t["px_rows"]
    )
    rows = "".join(f"<li><span>{when}</span><b>{what}</b><em>{where}</em></li>" for when, what, where in t["cv_rows"])

    store = f'href="{t["store_url"]}6842891669">{t["store"]}</a>'
    tales = f'<a class="go fill" href="{up}pamir-tales/web/">{t["web"]}</a><a class="go" {store}' if TALES_WEB else f'<a class="go fill" {store}'

    projects = [
        job("a", "mini-gcs", t["gcs_title"], (f'<p>{t["gcs_1"]}</p>', f'<p>{t["gcs_2"]}</p><p>{t["gcs_3"]}</p>'),
            "Qt 6, QML, C++20, UDP, Qt Test, CMake, GitHub Actions", [(GITHUB + "/mini-gcs", t["code"])],
            f'<picture><source media="(max-width: 640px)" srcset="{img}mini-gcs-s.webp" width="910" height="863">'
            f'<img class="shot" src="{img}mini-gcs.webp" width="1600" height="863" alt="{t["gcs_alt"]}"></picture>'),
        job("b", "pixelforge", t["px_title"],
            (f'<p>{t["px_1"]}</p><p>{t["px_2"]}</p>',
             ""),
            "C++20, CMake, GoogleTest, Google Benchmark, sanitizers, GitHub Actions", [(GITHUB + "/pixelforge", t["code"])],
            f'<figure><img class="shot" loading="lazy" src="{img}pixelforge.webp" srcset="{img}pixelforge-s.webp 760w, {img}pixelforge.webp 1400w" '
            f'sizes="(max-width: 860px) 90vw, 700px" width="1400" height="788" alt="{t["px_alt"]}">'
            f'<figcaption>{t["px_cap"]}</figcaption></figure>'
            f'<div class="gain"><p>{t["px_gain"]}</p><dl>{gains}</dl><p>{t["px_but"]}</p></div>'),
        job("c", "mini-job-scheduler", t["js_title"], (f'<p>{t["js_1"]}</p>', f'<p>{t["js_2"]}</p>'),
            "C++14, std::thread, PIMPL, CMake", [(GITHUB + "/mini-job-scheduler", t["code"])],
            f'<pre class="term" tabindex="0" lang="en">{TERMINAL}</pre>'),
        job("d", "flappy-bird", t["fb_title"], (f'<p>{t["fb_1"]}</p>', ""),
            "Qt 5, Qt Widgets, C++, CMake", [(GITHUB + "/flappy-bird", t["code"]), ("https://youtube.com/shorts/xDpE3ET5EFU", t["fb_video"])],
            f'<div class="pair"><img loading="lazy" src="{img}flappy-play.webp" width="401" height="631" alt="{t["fb_alt"][0]}">'
            f'<img loading="lazy" src="{img}flappy-over.webp" width="400" height="630" alt="{t["fb_alt"][1]}"></div>'),
    ]

    return f"""{head(lang, t, "" if lang == "en" else "tr/", up)}
<body>
<a class="skip" href="#projects">{t["skip"]}</a>
<header class="hero">
<div class="view" aria-hidden="true"><div class="world sky"></div>{dial()}</div>
<nav class="top">{nav}<a href="{other[0]}" hreflang="{other[1]}" lang="{other[1]}">{other[2]}</a></nav>
<div class="hello">
<h1>Pamir Fesçioğlu</h1>
<p>{t["lead"]}</p>
<p>{t["also"]}</p>
<div class="row"><a class="go main" href="#projects">{t["see"]}</a><a class="go" href="{up}cv/">CV</a><a class="go" href="{GITHUB}">GitHub</a><a class="go" href="{LINKEDIN}">LinkedIn</a></div>
</div>
</header>

<main>
<section class="band" id="projects"><div class="in projects">
<h2>{t["projects"]}</h2>
{chr(10).join(projects)}
</div></section>

<section class="band cv" id="cv"><div class="in">
<div>
<h2>{t["cv"]}</h2>
<p>{t["cv_1"]}</p>
<div class="row"><a class="go main" href="{up}cv/">{t["cv_read"]}</a><a class="go" href="{up}cv/pamir-fescioglu-cv.pdf">{t["cv_pdf"]}</a></div>
</div>
<ul class="path">{rows}</ul>
</div></section>

<section id="apps">
<div class="band apps-head"><div class="in"><h2>{t["apps"]}</h2><p>{t["apps_1"]}</p></div></div>
<article class="band station" id="station-shift">
<div class="sea"><picture><source media="(max-width: 640px)" srcset="{img}station-shift-s.webp" width="880" height="1000"><img loading="lazy" src="{img}station-shift.webp" width="2000" height="1000" alt="{t["sea_alt"]}"></picture></div>
<div class="in">
<div><h3 lang="en">Station Shift</h3><p>{t["ss_1"]}</p><p>{t["ss_2"]}</p><a class="go" href="{t["ss_href"]}">{t["ss_go"]}</a></div>
<video class="film" muted loop playsinline preload="none" width="1280" height="576" poster="{up}station-shift/img/video/poster.jpg" aria-label="{t["ss_alt"]}"><source src="{up}station-shift/img/video/gameplay.mp4" type="video/mp4"></video>
</div></article>
<div class="two">
<article class="app netce">
<div><h3 lang="tr">Netçe</h3><p>{t["nc_1"]}</p><div class="row"><a class="go fill" href="{t["store_url"]}6834457137">{t["store"]}</a><a class="go" href="{t["nc_href"]}">{t["about"]}</a></div></div>
<div class="phones"><picture><source media="(prefers-color-scheme: dark)" srcset="{img}netce-dark.webp"><img class="phone" loading="lazy" src="{img}netce-light.webp" width="560" height="1217" alt="{t["nc_alt"]}"></picture><img class="phone" loading="lazy" src="{img}netce-card.webp" width="560" height="1217" alt="{t["nc_alt2"]}"></div>
</article>
<article class="app tales">
<div><h3 lang="en">Pamir Tales</h3><p>{t["pt_1"]}</p><div class="row">{tales}<a class="go" href="{t["pt_href"]}">{t["about"]}</a></div></div>
<div class="phones"><img class="phone" loading="lazy" src="{img}pamir-tales.webp" width="560" height="1217" alt="{t["pt_alt"]}"><img class="phone" loading="lazy" src="{img}pamir-tales-read.webp" width="560" height="1217" alt="{t["pt_alt2"]}"></div>
</article>
</div>
</section>
</main>

<footer class="band ground"><div class="in">
<p>{t["foot"]}</p>
<p class="links"><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}/Pamirus.github.io">{t["source"]}</a></p>
</div></footer>
{SCRIPT}
</body>
</html>
"""


def not_found():
    # Served for every missing address of the whole site, so all links are absolute.
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found</title>
<meta name="robots" content="noindex">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="/home/home.css">
</head>
<body>
<main class="hero lost">
<div class="view" aria-hidden="true"><div class="world sky"></div>{dial()}</div>
<div class="hello">
<h1>Page not found</h1>
<p>There is no page at this address. <span lang="tr">Bu adreste bir sayfa yok.</span></p>
<div class="row"><a class="go main" href="/">Home page</a><a class="go" href="/tr/" lang="tr">Ana sayfa</a></div>
</div>
</main>
</body>
</html>
"""


def main():
    (ROOT / "tr").mkdir(exist_ok=True)
    (ROOT / "index.html").write_text(page("en"), encoding="utf-8")
    (ROOT / "tr/index.html").write_text(page("tr"), encoding="utf-8")
    (ROOT / "404.html").write_text(not_found(), encoding="utf-8")
    print("wrote index.html, tr/index.html, 404.html")


if __name__ == "__main__":
    main()
