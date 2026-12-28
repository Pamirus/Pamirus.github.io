"""The light and dark choice, for the home page (render.py), the 404 page and the CV (cv/render.py)."""

import hashlib
from pathlib import Path

HOME = Path(__file__).resolve().parent
TO = {"en": ("Dark theme", "Light theme"), "tr": ("Koyu tema", "Açık tema")}


# The browser's own bar takes the colour behind the menu (--hero-a and --band in home.css); theme.js changes it with the theme.
BAR = {"home": ("#ffe3d3", "#06142e"), "cv": ("#1a5ae0", "#0f46ad")}


def theme_script(up, page="home"):
    """For <head>: theme.js picks the colours before anything is drawn. Without scripts the system's stay."""
    version = hashlib.sha1((HOME / "theme.js").read_bytes()).hexdigest()[:8]
    light, dark = BAR[page]
    return (f'<meta name="theme-color" content="{light}" data-light="{light}" data-dark="{dark}">\n<script src="{up}home/theme.js?v={version}"></script>\n'
            "<noscript><style>.theme { display: none !important; }</style></noscript>")


def theme_button(lang):
    """A moon while it is light, a sun while it is dark; home.css shows one of the two."""
    dark, light = TO[lang]
    svg = ('<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" '
           'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="{}"/></svg>')
    moon = svg.format("M20.500 14.500A8.500 8.500 0 0 1 9.500 3.500a8.500 8.500 0 1 0 11 11z")
    sun = svg.format("M12 16.500a4.500 4.500 0 1 0 0-9 4.500 4.500 0 0 0 0 9zM12 2v2M12 20v2M2 12h2M20 12h2M4.900 4.900l1.400 1.400M17.700 17.700l1.400 1.400M4.900 19.100l1.400-1.400M17.700 6.300l1.400-1.400")
    return (f'<button type="button" class="theme"><span class="to-dark" title="{dark}">{moon}<span class="unseen">{dark}</span></span>'
            f'<span class="to-light" title="{light}">{sun}<span class="unseen">{light}</span></span></button>')
