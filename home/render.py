#!/usr/bin/env python3
"""Writes the home page (index.html in English, tr/index.html in Turkish) and 404.html.

    python3 home/render.py

The texts are in TEXT below, one dictionary per language. The CV has its own
script, cv/render.py: run that too after a change in home.css or theme.js.
"""

import hashlib
from pathlib import Path

from theme import theme_button, theme_script

ROOT = Path(__file__).resolve().parent.parent
SITE = "https://pamirus.github.io/"
GITHUB = "https://github.com/Pamirus"
LINKEDIN = "https://www.linkedin.com/in/zekipamir"

TEXT = {
    "en": {
        "title": "Pamir Fesçioğlu",
        "description": "C++ and Qt engineer in Istanbul: projects, CV and phone apps.",
        "skip": "Skip to the content",
        "nav": [("#home", "Home"), ("#cpp", "Projects"), ("#resume", "CV"), ("#phone", "Apps")],
        "other": ("tr/", "tr", "Türkçe"),
        "lead": "I am a software engineer in Istanbul. I build desktop interfaces in C++ and Qt: software that controls "
                "devices, draws live data and talks over the network.",
        "panel": {"title": "Motor panel", "speed": "Target", "load": "Load", "stop": "Stop", "start": "Start",
                  "unit": "rpm", "measured": "measured", "target": "target", "status": "Simulated motor, 50 samples a second", "halted": "Motor stopped",
                  "plot": "Chart: the motor's speed over the last 12 seconds, next to its target", "log": "Events",
                  "aimed": "Target {n} rpm", "reached": "Reached in {n} s", "loaded": "Load {n}", "stopped": "Stopped",
                  "started": "Started",
                  "intro": "<b>I build screens like this one.</b> It controls a device and draws its data live. Move a slider and the motor follows.",
                  "hint": "The motor is simulated, and this copy runs in your browser. The Qt lines show how such a screen is wired."},
        "also": "Outside work I make <a href=\"#mobile\">phone apps</a> and <a href=\"#station-shift\">a game</a>.",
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
        "gcs_why": [("Why Qt", "The UDP socket, the timers, the network thread and the screen all come from one library. "
                     "Decoded packets cross from the network thread to the interface as queued signals, so the code "
                     "needs no locks of its own."),
                    ("What I made faster", "A packet only marks the data as changed. The telemetry on the screen is refreshed "
                     "at most 30 times a second, however fast packets arrive. The map has two layers: the terrain "
                     "is drawn again only when the view moves.")],
        "gcs_alt": "mini-gcs during a simulated flight: mission list on the left, the route on the map, an artificial "
                   "horizon and battery, link and speed readouts on the right.",
        "px_title": "Photo filters, rewritten and measured stage by stage",
        "px_1": "It starts as plain C with <code>malloc</code> and <code>free</code> and arrives at C++20 with "
                "concepts, ranges and threads. Every stage has a git tag, tests and a benchmark on the same "
                "3840 × 2160 photo.",
        "px_2": "The <a href=\"https://github.com/Pamirus/pixelforge/blob/main/docs/summary.md\">write-up</a> also "
                "lists the guesses that turned out wrong.",
        "px_why": [("Why brightness got faster", "The first version widened every byte to 32 bits, so one instruction handled 4 "
                    "values. In 8-bit arithmetic it handles 16. I had blamed the memory; the measurement and the assembly "
                    "showed otherwise.")],
        "px_gain": "How much faster the last stage, v12, made the program's filters than the stage before (Apple A18 Pro; blur at radius 2)",
        "px_rows": [("Vertical flip in 64-byte pieces", "9.9×", 9.9), ("Horizontal flip with NEON", "8.6×", 8.6),
                    ("Blur with running sums", "7.8×", 7.8), ("Brightness in 8-bit arithmetic", "4.5×", 4.5),
                    ("Grayscale, vectorized loop", "4.1×", 4.1), ("Rotation in 16 × 16 blocks", "2.4×", 2.4)],
        "px_but": "Threads can go either way: on six of them, a histogram with counters per thread ran 2.9 times faster, "
                  "and one with atomic counters up to 33 times slower.",
        "px_alt": "One photo of a cat in five slanted strips: the original, grayscale, negative, threshold and edges.",
        "px_cap": "One photo through pixelforge's own filters: original, grayscale, negative, threshold, edges. "
                  "Photo by W.carter, CC0.",
        "js_title": "A job scheduler for the command line",
        "js_1": "Jobs wait in a thread-safe priority queue. Two worker threads take them in order and run them side by "
                "side, and you can list, follow and cancel jobs meanwhile.",
        "js_why": [("How it waits", "Workers with nothing to do sleep on a condition variable instead of asking the queue "
                    "again and again. The queue is not locked while a job runs, so jobs can be added and cancelled meanwhile.")],
        "fb_title": "Flappy Bird in Qt Widgets",
        "fb_1": "A clone of the arcade game, with textures I made myself.",
        "fb_why": [("Why Qt Widgets", "A game this small needs no engine. <code>QPainter</code> draws the scene, a "
                    "<code>QTimer</code> moves it on every 16 ms, and signals carry the score and the end of the game to the window.")],
        "fb_video": "Watch it on YouTube",
        "fb_alt": ("The bird flying between two green pipes.", "The game over screen after the bird hit a pipe."),
        "cv": "CV",
        "cv_1": "I studied electrical and electronics engineering and have worked in C++ and Qt since 2022. I am also "
                "doing a master's in electronics engineering at Gebze Technical University; most of my courses are on "
                "image and signal processing.",
        "cv_read": "Read the CV",
        "cv_file": "pamir-fescioglu-cv.pdf",
        "cv_pdf": "Download the PDF",
        "cv_rows": [("2024 – today", "Engineer, C++ and Qt", "Desktop software that controls and monitors field equipment"),
                    ("2022 – 2023", "Software engineer, C++ and Qt", "Enterprise VoIP desk phones, on Linux"),
                    ("2026 – today", "MSc, electronics engineering", "Gebze Technical University"),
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
        "store": "App Store (Turkey)",
        "about": "About the app",
        "pt_open": "Open Pamir Tales",
        "nc_href": "netce-site/en/",
        "pt_href": "pamir-tales/",
        # Both apps are sold in Turkey only: without /tr/ the link is a 404 abroad.
        "store_url": "https://apps.apple.com/tr/app/id",
        "foot": "Pamir Fesçioğlu, Istanbul. This site sets no cookies and has no trackers.",
        "source": "Source of this site",
    },
    "tr": {
        "title": "Pamir Fesçioğlu",
        "description": "İstanbul'da C++ ve Qt mühendisi: projeler, CV ve telefon uygulamaları.",
        "skip": "İçeriğe geç",
        "nav": [("#home", "Ana sayfa"), ("#cpp", "Projeler"), ("#resume", "CV"), ("#phone", "Uygulamalar")],
        "other": ("../", "en", "English"),
        "lead": "İstanbul'da yazılım mühendisiyim. C++ ve Qt ile masaüstü arayüzleri yapıyorum: cihazları kontrol eden, "
                "canlı veri çizen ve ağ üzerinden konuşan yazılımlar.",
        "panel": {"title": "Motor paneli", "speed": "Hedef hız", "load": "Yük", "stop": "Durdur", "start": "Başlat",
                  "unit": "dev/dk", "measured": "ölçülen", "target": "hedef", "status": "Sanal motor, saniyede 50 ölçüm", "halted": "Motor durduruldu",
                  "plot": "Grafik: motorun son 12 saniyedeki hızı ve hedefi", "log": "Olaylar",
                  "aimed": "Hedef {n} dev/dk", "reached": "{n} saniyede ulaştı", "loaded": "Yük {n}", "stopped": "Durduruldu",
                  "started": "Başlatıldı",
                  "intro": "<b>Bu tür ekranlar yazıyorum.</b> Ekran bir cihazı yönetir, verisini canlı çizer. Kaydırıcıyı oynat, motor ona uysun.",
                  "hint": "Motor sanal, bu örnek de tarayıcında çalışıyor. Qt satırları böyle bir ekranın nasıl bağlandığını gösteriyor."},
        "also": "İş dışında <a href=\"#mobile\">telefon uygulamaları</a> ve <a href=\"#station-shift\">bir oyun</a> yapıyorum.",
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
        "gcs_why": [("Neden Qt?", "UDP soketi, zamanlayıcılar, ağ thread'i ve ekran tek kütüphaneden geliyor. Çözülen paketler "
                     "ağ thread'inden arayüze kuyruklu sinyalle geçiyor; bu yüzden kendi kodumda tek bir kilit yok."),
                    ("Neyi hızlandırdım?", "Gelen paket yalnız verinin değiştiğini işaretliyor. Ekrandaki telemetri, paketler ne "
                     "kadar hızlı gelirse gelsin saniyede en çok 30 kez yenileniyor. Harita iki katman: zemin yalnız "
                     "görünüm değişince yeniden çiziliyor.")],
        "gcs_alt": "mini-gcs, simülasyon uçuşu sırasında: solda görev listesi, ortada haritadaki rota, sağda yapay ufuk ile "
                   "batarya, bağlantı ve hız göstergeleri.",
        "px_title": "Aşama aşama yeniden yazılıp ölçülen fotoğraf filtreleri",
        "px_1": "<code>malloc</code> ve <code>free</code> kullanan düz C ile başlıyor; concept, range ve thread "
                "kullanan C++20'ye varıyor. Her aşamanın bir git etiketi, testleri ve aynı 3840 × 2160 fotoğraf "
                "üzerinde bir ölçümü var.",
        "px_2": "<a href=\"https://github.com/Pamirus/pixelforge/blob/main/docs/summary.md\">Sonuç yazısında</a> yanlış "
                "çıkan tahminlerim de duruyor.",
        "px_why": [("Parlaklık neden hızlandı?", "İlk sürüm her baytı 32 bite genişletiyordu, bir komut 4 değer işliyordu. 8 bit "
                    "aritmetikte 16 değer işliyor. Ben suçu bellekte aramıştım; ölçüm ve assembly çıktısı öyle olmadığını gösterdi.")],
        "px_gain": "Son aşama olan v12, programın filtrelerini bir önceki aşamaya göre kaç kat hızlandırdı (Apple A18 Pro; "
                   "bulanıklaştırmada yarıçap 2)",
        "px_rows": [("Parça parça dikey çevirme", "9,9 kat", 9.9), ("NEON ile yatay çevirme", "8,6 kat", 8.6),
                    ("Kayan toplamla bulanıklaştırma", "7,8 kat", 7.8), ("8 bit aritmetikle parlaklık", "4,5 kat", 4.5),
                    ("Vektörleşen gri tonlama", "4,1 kat", 4.1),
                    ("16 × 16 bloklarla döndürme", "2,4 kat", 2.4)],
        "px_but": "Thread'ler iki yöne de götürebiliyor: altı thread'de thread başına sayaçlı histogram 2,9 kat hızlandı, "
                  "atomik sayaçlı olan 33 kata kadar yavaşladı.",
        "px_alt": "Bir kedi fotoğrafı beş eğik şerit hâlinde: özgün hâli, gri tonlama, negatif, eşikleme ve kenarlar.",
        "px_cap": "Tek fotoğraf, pixelforge'un kendi filtreleriyle: özgün hâli, gri tonlama, negatif, eşikleme, kenarlar. "
                  "Fotoğraf: W.carter, CC0.",
        "js_title": "Komut satırı için iş zamanlayıcı",
        "js_1": "İşler, thread güvenli bir öncelik kuyruğunda bekler. İki işçi thread bunları sırayla alıp yan yana "
                "çalıştırır; bu sırada işler listelenebilir, izlenebilir, iptal edilebilir.",
        "js_why": [("Nasıl bekliyor?", "İşi olmayan thread, kuyruğu sürekli yoklamak yerine condition variable üzerinde uyuyor. "
                    "Kuyruk iş çalışırken kilitli kalmıyor; o sırada yeni iş eklenebiliyor, bekleyen iptal edilebiliyor.")],
        "fb_title": "Qt Widgets ile Flappy Bird",
        "fb_1": "Klasik oyunun bir kopyası. Görsellerini kendim yaptım.",
        "fb_why": [("Neden Qt Widgets?", "Bu kadar küçük bir oyun için oyun motoru gerekmiyor. Sahneyi <code>QPainter</code> çiziyor, "
                    "<code>QTimer</code> 16 ms'de bir ilerletiyor; skor ve oyunun bitişi pencereye sinyalle gidiyor.")],
        "fb_video": "YouTube'da izle",
        "fb_alt": ("Kuş iki yeşil borunun arasında uçuyor.", "Kuş boruya çarptıktan sonra oyun bitti ekranı."),
        "cv": "CV",
        "cv_1": "Elektrik-elektronik mühendisliği okudum, 2022'den beri C++ ve Qt ile çalışıyorum. Bir yandan Gebze Teknik "
                "Üniversitesi'nde elektronik mühendisliği yüksek lisansı yapıyorum; derslerimin çoğu görüntü ve sinyal "
                "işleme üzerine.",
        "cv_read": "CV'yi oku",
        "cv_file": "pamir-fescioglu-cv-tr.pdf",
        "cv_pdf": "PDF'i indir",
        "cv_rows": [("2024 – bugün", "Mühendis, C++ ve Qt", "Saha cihazlarını kontrol eden ve izleyen masaüstü yazılımları"),
                    ("2022 – 2023", "Yazılım mühendisi, C++ ve Qt", "Linux üzerinde kurumsal VoIP masa telefonları"),
                    ("2026 – bugün", "Yüksek lisans, elektronik mühendisliği", "Gebze Teknik Üniversitesi"),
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
        "pt_open": "Pamir Tales'i aç",
        "nc_href": "../netce-site/",
        "pt_href": "../pamir-tales/",
        "store_url": "https://apps.apple.com/tr/app/id",
        "foot": "Pamir Fesçioğlu, İstanbul. Bu sitede çerez ve izleyici yok.",
        "source": "Bu sitenin kaynağı",
    },
}


def window(title, body, kind=""):
    """A desktop window: the title bar with its three buttons, and what is in it."""
    return (
        f'<div class="win {kind}"><div class="bar"><span>{title}</span>'
        '<svg viewBox="0 0 74 12" width="74" height="12" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true">'
        '<path d="M1 6h10M32.500 1.500h9v9h-9zM63 1l10 10M73 1L63 11"/></svg></div>' + body + "</div>"
    )


def panel(t):
    """The interface on the first screen. home/panel.js brings it to life."""
    w = t["panel"]

    def widget(qt, order, body, kind=""):
        return f'<div class="w {kind}" data-qt="{qt}" style="--i:{order}">{body}</div>'

    def slider(name, label, value, highest, step):
        return (
            f'<label for="{name}">{label}</label><span class="now" data-is="{name}-value" aria-hidden="true"></span>'
            f'<input type="range" id="{name}" data-is="{name}" min="0" max="{highest}" step="{step}" value="{value}">'
        )

    body = (
        '<div class="work"><div class="knobs">'
        + widget("QLabel", 0, f'<b data-is="rpm">1800</b> {w["unit"]}', "rpm")
        + widget("QSlider", 1, slider("speed", w["speed"], 1800, 3000, 50))
        + widget("QSlider", 2, slider("load", w["load"], 20, 100, 5))
        + widget("QPushButton", 3, f'<button type="button" data-is="power">{w["stop"]}</button>')
        + "</div>"
        + widget("Plot : QWidget", 4, f'<canvas data-is="plot" role="img" aria-label="{w["plot"]}"></canvas>'
                 f'<p class="key"><i></i>{w["measured"]}<i class="dash"></i>{w["target"]}</p>', "plot")
        + widget("QListView", 5, f'<ul data-is="log" aria-label="{w["log"]}"></ul>', "log")
        + "</div>"
        + widget("QStatusBar", 6, f'<i></i><span data-is="status" role="status">{w["status"]}</span>', "status")
    )
    code = (
        '<pre class="code" data-is="code" aria-hidden="true"><span class="hot">connect(<i data-is="from">speed</i>, &amp;<b data-is="signal">QSlider::valueChanged</b>,\n'
        '        <i>motor</i>, &amp;<b data-is="slot">Motor::setTarget</b>);</span>\n'
        'connect(<i>motor</i>, &amp;<b>Motor::measured</b>,\n        <i>plot</i>,  &amp;<b>Plot::append</b>);</pre>'
    )
    words = "".join(f' data-{key}="{w[key]}"' for key in ("unit", "stop", "start", "aimed", "reached", "loaded", "stopped", "started", "status", "halted"))
    return (
        f'<section class="panel" aria-label="{w["title"]}"{words}><p class="intro">{w["intro"]}</p>' + window(w["title"], body)
        + f'<div class="under"><p class="hint">{w["hint"]}</p>{code}</div>'
        '<svg class="ghost" viewBox="0 0 24 28" width="24" height="28" aria-hidden="true"><path d="M3 2v20l5.200-4.600 3.500 8.200 3.900-1.700-3.500-8H19z" fill="#fff" stroke="#14202e" stroke-width="1.800" stroke-linejoin="round"/></svg></section>'
    )


SCRIPT = """<script>
{
  // The menu scrolls without leaving the section in the address: opening the page again starts at the top.
  for (const link of document.querySelectorAll('a[href^="#"]')) link.addEventListener('click', e => {
    const to = document.getElementById(link.hash.slice(1));
    if (!to || e.metaKey || e.ctrlKey || e.shiftKey) return;
    e.preventDefault();
    if (link.hash === '#home') scrollTo({ top: 0 }); else to.scrollIntoView();
    to.tabIndex = -1; to.focus({ preventScroll: true });
    history.replaceState(null, '', location.pathname + location.search);
  });
  // The game's video plays only while it is on screen, and never for people who prefer less motion.
  const film = document.querySelector('video.film');
  if (film && matchMedia('(prefers-reduced-motion:no-preference)').matches)
    new IntersectionObserver(([it]) => it.isIntersecting ? film.play().catch(() => {}) : film.pause(), { threshold: .4 }).observe(film);
}
</script>"""


def version(name):
    # In the address, so that nobody gets a new page with an old style sheet.
    return hashlib.sha1((ROOT / "home" / name).read_bytes()).hexdigest()[:8]


def icons(up):
    # Browsers keep an icon for weeks: raise the number when it changes.
    return (f'<link rel="icon" href="{up}favicon.ico?v=4" sizes="32x32">\n'
            f'<link rel="icon" href="{up}favicon.svg?v=4" type="image/svg+xml">\n'
            f'<link rel="apple-touch-icon" href="{up}apple-touch-icon.png?v=4">')


def head(lang, t, path, up):
    url = SITE + path
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["description"]}">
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
{icons(up)}
{theme_script(up)}
<link rel="preload" href="{up}home/fonts/geist-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}home/home.css?v={version("home.css")}">
</head>"""


def why(notes):
    """Short notes on the choices behind a project."""
    return '<dl class="why">' + "".join(f"<div><dt>{q}</dt><dd>{a}</dd></div>" for q, a in notes) + "</dl>"


def phone(img, up, alt):
    """A phone's screen that follows the theme."""
    return (f'<picture><source data-dark media="(prefers-color-scheme: dark)" srcset="{img}{up}-dark.webp">'
            f'<img class="phone" loading="lazy" src="{img}{up}-light.webp" width="560" height="1217" alt="{alt}"></picture>')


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
    # One address for Pamir Tales: the introduction, or the feed for whoever is signed in there.
    tales = f'<a class="go main" href="{t["pt_href"]}">{t["pt_open"]}</a><a class="go" {store}'

    projects = [
        job("a", "mini-gcs", t["gcs_title"], (f'<p>{t["gcs_1"]}</p>', f'<p>{t["gcs_2"]}</p>{why(t["gcs_why"])}'),
            "Qt 6, QML, C++20, UDP, Qt Test, CMake, GitHub Actions", [(GITHUB + "/mini-gcs", t["code"])],
            f'<picture><source media="(max-width: 640px)" srcset="{img}mini-gcs-s.webp" width="910" height="863">'
            f'<img class="shot" src="{img}mini-gcs.webp" width="1600" height="863" alt="{t["gcs_alt"]}"></picture>'),
        job("b", "pixelforge", t["px_title"],
            (f'<p>{t["px_1"]}</p><p>{t["px_2"]}</p>',
             why(t["px_why"])),
            "C++20, CMake, GoogleTest, Google Benchmark, sanitizers, GitHub Actions", [(GITHUB + "/pixelforge", t["code"])],
            f'<figure><img class="shot" loading="lazy" src="{img}pixelforge.webp" srcset="{img}pixelforge-s.webp 760w, {img}pixelforge.webp 1400w" '
            f'sizes="(max-width: 860px) 90vw, 700px" width="1400" height="788" alt="{t["px_alt"]}">'
            f'<figcaption>{t["px_cap"]}</figcaption></figure>'
            f'<div class="gain"><p>{t["px_gain"]}</p><dl>{gains}</dl><p>{t["px_but"]}</p></div>'),
        job("c", "mini-job-scheduler", t["js_title"], (f'<p>{t["js_1"]}</p>', why(t["js_why"])),
            "C++14, std::thread, PIMPL, CMake", [(GITHUB + "/mini-job-scheduler", t["code"])],
            f'<pre class="term" tabindex="0" lang="en">{TERMINAL}</pre>'),
        job("d", "flappy-bird", t["fb_title"], (f'<p>{t["fb_1"]}</p>', why(t["fb_why"])),
            "Qt 5, Qt Widgets, C++, CMake", [(GITHUB + "/flappy-bird", t["code"]), ("https://youtube.com/shorts/xDpE3ET5EFU", t["fb_video"])],
            f'<div class="pair"><img loading="lazy" src="{img}flappy-play.webp" width="401" height="631" alt="{t["fb_alt"][0]}">'
            f'<img loading="lazy" src="{img}flappy-over.webp" width="400" height="630" alt="{t["fb_alt"][1]}"></div>'),
    ]

    return f"""{head(lang, t, "" if lang == "en" else "tr/", up)}
<body>
<a class="skip" href="#cpp">{t["skip"]}</a>
<div class="stay"><nav class="top">{nav}<a href="{other[0]}" hreflang="{other[1]}" lang="{other[1]}"><span class="long">{other[2]}</span><span class="short">{other[1].upper()}</span></a>{theme_button(lang)}</nav></div>
<header class="hero" id="home">
<div class="first">
<div class="hello">
<h1>Pamir Fesçioğlu</h1>
<p>{t["lead"]}</p>
<p>{t["also"]}</p>
<div class="row"><a class="go main" href="#cpp">{t["see"]}</a><a class="go" href="cv/">CV</a><a class="go" href="{GITHUB}">GitHub</a><a class="go" href="{LINKEDIN}">LinkedIn</a></div>
</div>
{panel(t)}
</div>
</header>

<main>
<section class="band" id="cpp"><div class="in projects">
<h2>{t["projects"]}</h2>
{chr(10).join(projects)}
</div></section>

<section class="band cv" id="resume"><div class="in">
<div>
<h2>{t["cv"]}</h2>
<p>{t["cv_1"]}</p>
<div class="row"><a class="go main" href="cv/">{t["cv_read"]}</a><a class="go" href="cv/{t["cv_file"]}">{t["cv_pdf"]}</a></div>
</div>
<ul class="path">{rows}</ul>
</div></section>

<section id="phone">
<div class="band apps-head"><div class="in"><h2>{t["apps"]}</h2><p>{t["apps_1"]}</p></div></div>
<article class="band station" id="station-shift">
<div class="sea"><picture><source media="(max-width: 640px)" srcset="{img}station-shift-s.webp" width="880" height="1000"><img loading="lazy" src="{img}station-shift.webp" width="2000" height="1000" alt="{t["sea_alt"]}"></picture></div>
<div class="in">
<div><h3 lang="en">Station Shift</h3><p>{t["ss_1"]}</p><p>{t["ss_2"]}</p><a class="go" href="{t["ss_href"]}">{t["ss_go"]}</a></div>
<video class="film" muted loop playsinline preload="none" width="1280" height="576" poster="{up}station-shift/img/video/poster.jpg" aria-label="{t["ss_alt"]}"><source src="{up}station-shift/img/video/gameplay.mp4" type="video/mp4"></video>
</div></article>
<div class="two" id="mobile">
<article class="app netce">
<div><h3 lang="tr">Netçe</h3><p>{t["nc_1"]}</p><div class="row"><a class="go main" href="{t["store_url"]}6834457137">{t["store"]}</a><a class="go" href="{t["nc_href"]}">{t["about"]}</a></div></div>
<div class="phones">{phone(img, "netce", t["nc_alt"])}<img class="phone" loading="lazy" src="{img}netce-card.webp" width="560" height="1217" alt="{t["nc_alt2"]}"></div>
</article>
<article class="app tales">
<div><h3 lang="en">Pamir Tales</h3><p>{t["pt_1"]}</p><div class="row">{tales}</div></div>
<div class="phones">{phone(img, "pamir-tales", t["pt_alt"])}{phone(img, "pamir-tales-read", t["pt_alt2"])}</div>
</article>
</div>
</section>
</main>

<footer class="band end"><div class="in">
<p>{t["foot"]}</p>
<p class="links"><a href="{GITHUB}">GitHub</a><a href="{LINKEDIN}">LinkedIn</a><a href="{GITHUB}/Pamirus.github.io">{t["source"]}</a></p>
</div></footer>
<script src="{up}home/panel.js?v={version("panel.js")}"></script>
<script src="{up}home/signal.js?v={version("signal.js")}"></script>
{SCRIPT}
</body>
</html>
"""


def not_found():
    # Served for every missing address of the whole site, so all links are absolute.
    box = window(
        "404",
        '<div class="ask"><h1>Page not found</h1>'
        '<p>There is no page at this address. <span lang="tr">Bu adreste bir sayfa yok.</span></p>'
        '<div class="row"><a class="go" href="/tr/" lang="tr">Ana sayfa</a><a class="go main" href="/">Home page</a></div></div>',
        "box",
    )
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Page not found</title>
<meta name="robots" content="noindex">
{icons("/")}
{theme_script("/")}
<link rel="stylesheet" href="/home/home.css?v={version("home.css")}">
</head>
<body>
<main class="hero lost">
{box}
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
