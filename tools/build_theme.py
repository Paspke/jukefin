"""Builds theme/jukefin.css, theme/jukefin-no-covers.css and theme/extras/*.css from theme/src/*.css, the colours, words, fonts and covers below.
Usage: python tools/build_theme.py   Needs nothing but Python 3.9 or newer"""
import base64, json, math, pathlib, re

root = pathlib.Path(__file__).resolve().parent.parent
VERSION = (root / "VERSION").read_text().strip()
font = lambda name: f'url("data:font/woff2;base64,{base64.b64encode((root / "theme/fonts" / name).read_bytes()).decode()}") format("woff2")'
outlines = json.loads((root / "tools/outlines.json").read_text())


def data(svg):
    for a, b in (("%", "%25"), ('"', "'"), ("#", "%23"), ("<", "%3C"), (">", "%3E")): svg = svg.replace(a, b)
    return f'url("data:image/svg+xml,{svg}")'


svg = lambda w, h, body: data(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}">{body}</svg>')

# ── Accent colours ──
# name: (dark: surface, hovered surface, text and icons on dark) (light: surface, hovered surface, text on light), ink on the surface in dark and light
ACCENTS = {
    "green": ("#1ed760", "#3be477", "#1ed760", "#1ed760", "#1fdf64", "#0b7a33", "#000", "#000"),
    "blue": ("#4db2ff", "#74c4ff", "#4db2ff", "#4db2ff", "#74c4ff", "#0a62a8", "#000", "#000"),
    "violet": ("#b59bff", "#c8b4ff", "#b59bff", "#b59bff", "#c8b4ff", "#6039c9", "#000", "#000"),
    "pink": ("#ff7ab6", "#ff9bc8", "#ff7ab6", "#ff7ab6", "#ff9bc8", "#b81e69", "#000", "#000"),
    "orange": ("#ff9d42", "#ffb36c", "#ff9d42", "#ff9d42", "#ffb36c", "#a04a00", "#000", "#000"),
    "mono": ("#ffffff", "#e6e6e6", "#ffffff", "#121212", "#333333", "#121212", "#000", "#fff"),
}
# Jellyfin theme: accent. "Light" is the light side of green
WORLDS = {"dark": "green", "appletv": "mono", "blueradiance": "blue", "purplehaze": "violet", "wmc": "orange"}
channels = lambda colour: " ".join(str(int(colour[i:i + 2], 16)) for i in (1, 3, 5))


def accent(name):
    a, ah, at, l, lh, lt, on, lon = ACCENTS[name]
    return f"    --juk-accent: light-dark({l}, {a}); --juk-accent-hover: light-dark({lh}, {ah}); --juk-accent-text: light-dark({lt}, {at}); --juk-on: light-dark({lon}, {on});"


def accents_css():
    out = []
    for theme, name in WORLDS.items():
        sel = ":root, :root[data-theme]" if theme == "dark" else f':root[data-theme="{theme}"]'
        out.append(f"/* {name.capitalize()} */\n{sel} {{\n    color-scheme: dark; --juk-rgb: {channels(ACCENTS[name][2])};\n{accent(name)}\n}}")
    out.append(f':root[data-theme="light"] {{ --juk-rgb: {channels(ACCENTS["green"][5])}; }}')
    return "\n".join(out)


def accent_extra(name):
    return f"""/* Jukefin {VERSION} accent: {name.capitalize()}, dark and light. Built file. Load it after the theme. */
:root:root:root {{
    --juk-rgb: {channels(ACCENTS[name][2])};
{accent(name)}
}}
:root:root:root[data-theme="light"] {{ --juk-rgb: {channels(ACCENTS[name][5])}; }}
"""


# ── Words the theme adds itself: the heading of the library and the small line above a title. Other languages simply do not show them ──
WORDS = {  #      library            movie        series        album       artist        episode      playlist      person
    "en": ("Your Library", "Movie", "Series", "Album", "Artist", "Episode", "Playlist", "Person"),
    "de": ("Deine Bibliothek", "Film", "Serie", "Album", "Künstler", "Folge", "Playlist", "Person"),
    "fr": ("Votre bibliothèque", "Film", "Série", "Album", "Artiste", "Épisode", "Playlist", "Personne"),
    "es": ("Tu biblioteca", "Película", "Serie", "Álbum", "Artista", "Episodio", "Lista", "Persona"),
    "it": ("La tua libreria", "Film", "Serie", "Album", "Artista", "Episodio", "Playlist", "Persona"),
    "nl": ("Jouw bibliotheek", "Film", "Serie", "Album", "Artiest", "Aflevering", "Afspeellijst", "Persoon"),
    "pt": ("A tua biblioteca", "Filme", "Série", "Álbum", "Artista", "Episódio", "Playlist", "Pessoa"),
    "pl": ("Twoja biblioteka", "Film", "Serial", "Album", "Wykonawca", "Odcinek", "Playlista", "Osoba"),
    "sv": ("Ditt bibliotek", "Film", "Serie", "Album", "Artist", "Avsnitt", "Spellista", "Person"),
    "da": ("Dit bibliotek", "Film", "Serie", "Album", "Kunstner", "Afsnit", "Playliste", "Person"),
}
KEYS = "library movie series album artist episode playlist person".split()
words_css = lambda: "\n".join(f":root:lang({lang}) {{ " + " ".join(f'--juk-w-{k}: "{w}";' for k, w in zip(KEYS, line)) + " }" for lang, line in WORDS.items())

# ── Logo: four bars of an equaliser in the outline of a fin ──
BARS = ((6, 34), (29, 60), (52, 92), (75, 48))   # x, height


def mark(x=0, y=0, s=1.0):
    r = 9.5 * s
    return "".join(f"M{x + bx * s:.2f} {y + (96 - h) * s + r:.2f}a{r:.2f} {r:.2f} 0 0 1 {2 * r:.2f} 0v{h * s - 2 * r:.2f}a{r:.2f} {r:.2f} 0 0 1-{2 * r:.2f} 0z" for bx, h in BARS)


LOGO_WIDTH = 112 + outlines["wordmark-width"]
wordmark = lambda: f'<path d="{mark(0, 2, .96)}"/><path transform="translate(110 84)" d="{outlines["wordmark"]}"/>'


def logo_css():
    return f'''/* ══ 24. LOGO ═════════════════════════════════════════════════════════════
   Both pictures are masks, painted in one colour. Use your own: see the README */
:root {{
    --juk-logo-ratio: {LOGO_WIDTH / 100:.3f};
    --juk-logo-mask: {svg(round(LOGO_WIDTH), 100, wordmark())};
    --juk-mark-mask: {svg(100, 100, f'<path d="{mark()}"/>')};
    --juk-icon-shape: "{mark(20, 20, .6)}";   /* read by add-ons/jukefin-favicon.js */
    --juk-logo-paint: linear-gradient(var(--juk-text), var(--juk-text));
    --juk-mark-paint: linear-gradient(var(--juk-accent-text), var(--juk-accent-text));
}}
'''


# ── Library covers: a strong colour, the name on top, a tilted record sleeve in the corner ──
LIB = ".card:is([data-type=CollectionFolder], [data-type=UserView])"
TYPES = "movies tvshows boxsets livetv books music musicvideos playlists".split()
ALL = LIB + ":is(" + ", ".join(f"[data-collectiontype={t}]" for t in TYPES) + ")"
by_type = lambda t: f"{LIB}[data-collectiontype={t}]"
by_name = lambda t, word, prefix: f"{by_type(t)}:is([data-path*={word} i], [data-prefix={prefix} i])"   # recognised by path or library name
c = lambda x, y, r, f, o=1: f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" fill-opacity="{o}"/>'
ring = lambda x, y, r, w, f, o=1: f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{f}" stroke-width="{w}" stroke-opacity="{o}"/>'
bar = lambda x, y, w, h, f, o=1, r=0: f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" fill-opacity="{o}"/>'
ray = lambda a, f, o: f'<path d="M0 0L{420 * math.cos(a - .13):.0f} {420 * math.sin(a - .13):.0f}L{420 * math.cos(a + .13):.0f} {420 * math.sin(a + .13):.0f}z" fill="{f}" fill-opacity="{o}"/>'
PATTERNS = {   # drawn on a square from -280 to 280
    "moon": lambda p, q: c(0, 0, 215, q) + c(-70, -60, 215, p, .35),
    "screen": lambda p, q: "".join(bar(-280, -280 + 80 * i, 560, 40, q, .28 + .09 * i) for i in range(7)),
    "rays": lambda p, q: "".join(ray(i * math.pi / 6, q, .75) for i in range(12)),
    "stack": lambda p, q: "".join(bar(-190 + 46 * i, -230 + 46 * i, 290, 290, q, .3 + .25 * i, 26) for i in range(3)),
    "waves": lambda p, q: "".join(ring(0, 0, 90 + 62 * i, 26, q, .9 - .2 * i) for i in range(4)),
    "shelf": lambda p, q: "".join(bar(-270 + 78 * i, -40 - [150, 200, 120, 230, 170, 210, 140][i], 62, 620, q, .45 + .07 * i, 8) for i in range(7)),
    "panels": lambda p, q: bar(-245, -245, 300, 220, q, .8, 10) + bar(75, -245, 170, 220, q, .45, 10) + bar(-245, -5, 170, 250, q, .45, 10) + bar(-55, -5, 300, 250, q, .8, 10),
    "dots": lambda p, q: "".join(c(-250 + 72 * x + 36 * (y % 2), -250 + 62 * y, 8 + 2.6 * y, q, .8) for y in range(9) for x in range(8)),
    "record": lambda p, q: c(0, 0, 235, "#000", .55) + "".join(ring(0, 0, 130 + 26 * i, 3, "#fff", .22) for i in range(4)) + c(0, 0, 150, q),
    "beat": lambda p, q: "".join(bar(-262 + 66 * i, 250 - h, 44, h, q, .85, 22) for i, h in enumerate((170, 300, 230, 420, 340, 470, 260, 380))),
    "lines": lambda p, q: "".join(bar(-230, -220 + 84 * i, [460, 360, 420, 300, 440, 340][i], 38, q, .75, 19) for i in range(6)),
}
# name, selectors, icon, ground, sleeve, pattern colour, icon colour, pattern
COVERS = [
    ("movies", [by_type("movies")], "movie", "#1f3a78", "#0c1838", "#f5b83d", "#0c1838", "moon"),
    ("shows", [by_type("tvshows")], "tv", "#7a2bd6", "#2a0b57", "#ff7ac6", "#fff", "screen"),
    ("anime", [by_name("tvshows", "anime", "ANI"), by_name("movies", "anime", "ANI")], "swords", "#d6175a", "#fff0e0", "#ff5d5d", "#4a0320", "rays"),
    ("collections", [by_type("boxsets")], "stacks", "#0a6a5c", "#04332c", "#7fe3c4", "#04332c", "stack"),
    ("live-tv", [by_type("livetv")], "sensors", "#c93a12", "#4d0f02", "#ffb37a", "#fff", "waves"),
    ("books", [by_type("books")], "menu_book", "#8a5433", "#f4dfc2", "#c98a54", "#4a2712", "shelf"),
    ("manga", [by_name("books", "manga", "MAN")], "two_pager", "#4a4f5a", "#f2f2f2", "#9aa1ad", "#16181d", "panels"),
    ("comics", [by_name("books", "comic", "COM")], "chat_bubble", "#a84a00", "#ffd84a", "#ff8a3c", "#3b1700", "dots"),
    ("music", [by_type("music")], "music_note", "#0d7a3a", "#8ef0a8", "#1ed760", "#04270f", "record"),
    ("music-videos", [by_type("musicvideos")], "music_video", "#c4157f", "#3d0230", "#ff8fd0", "#fff", "beat"),
    ("playlists", [by_type("playlists")], "queue_music", "#2b6a8c", "#d9f1ff", "#8cc8e8", "#0b2f42", "lines"),
]


def cover(icon, ground, sleeve, colour, ink, pattern):
    k = {"record": .8, "beat": 1.35}.get(pattern, 1.6)
    return svg(1600, 900, f'<defs><clipPath id="c"><rect x="-280" y="-280" width="560" height="560" rx="22"/></clipPath></defs><path fill="{ground}" d="M0 0h1600v900H0z"/>'
               f'<g transform="translate(1290 590) rotate(24)"><rect x="-292" y="-268" width="580" height="580" rx="30" fill="#000" fill-opacity=".22"/><g clip-path="url(#c)"><path fill="{sleeve}" d="M-280-280h560v560h-560z"/>{PATTERNS[pattern](sleeve, colour)}<path fill="{ink}" transform="scale({k})" d="{outlines[icon]}"/></g></g>')


def covers_css():
    css = f'''/* ══ 25. LIBRARY COVERS ═══════════════════════════════════════════════════ */
{ALL} .cardScalable {{ container-type: inline-size; }}
{ALL} .cardImageContainer {{ background: var(--art) center / cover no-repeat, var(--ground) !important; transition: filter var(--juk-hover-time) var(--juk-ease); }}
{ALL} :is(.cardImageIcon, .blurhash-canvas, .cardText) {{ display: none; }}
{ALL} .cardPadder {{ background: var(--ground) !important; }}
{ALL} .cardOverlayContainer {{ background: none !important; }}
@media (hover: hover) and (pointer: fine) {{ {ALL}:hover .cardImageContainer {{ filter: brightness(1.12); }} }}
/* Library name, top left */
{ALL} .cardImageContainer::after, .layout-tv {ALL}::after {{
    content: var(--juk-cover-names, attr(aria-label)); position: absolute; left: 6cqw; top: 5cqw; max-width: 80cqw; color: #fff;
    font: 800 9cqw/1.08 var(--juk-font); letter-spacing: -0.03em; text-wrap: balance; overflow-wrap: anywhere; pointer-events: none;
}}
/* TV layout: the card itself carries the name */
.layout-tv {ALL} {{ position: relative; container-type: inline-size; }}
.layout-tv {ALL}::after {{ left: 11cqw; top: 10cqw; max-width: 74cqw; z-index: 1; font-size: 8cqw; }}
'''
    for name, sel, icon, *look in COVERS:
        css += f'{", ".join(sel)} {{ --ground: {look[0]}; --art: var(--juk-cover-{name}, {cover(icon, *look)}); }}\n'
    return css


# ── Put everything together ──
head = f'''/*!
 * Jukefin {VERSION} – Jellyfin 12 in the style of a music streaming app
 * MIT License. Built file, please edit theme/src instead.
 * Fonts: Figtree (SIL OFL 1.1), Material Symbols Rounded (Apache 2.0), both as small subsets
 */
@font-face {{ font-family: "Jukefin Text"; font-weight: 300 900; font-display: swap; src: {font("text.woff2")}; }}
@font-face {{ font-family: "Jukefin Icons"; font-display: block; src: {font("icons.woff2")}; }}
'''
# @@FRAME@@: the desktop frame, as soon as Jellyfin shows its links in the bar. Not in the player and not on TVs
FRAME = ":root:not(.layout-tv):has(.MuiAppBar-root:not(.osdHeader) > .MuiToolbar-root:first-child > .MuiStack-root > :nth-child(2))"
# @@STRIP@@: "Your Library" as a narrow strip
STRIP = (root / "tools/strip.css").read_text()
sources = "\n".join(p.read_text() for p in sorted((root / "theme/src").glob("*.css")))
light_only = "\n".join(re.findall(r"@@LIGHT:start@@\n(.*?)@@LIGHT:end@@\n", sources, re.S))
body = re.sub(r"@@LIGHT:(start|end)@@\n", "", sources).replace("@@ACCENTS@@", accents_css()).replace("@@WORDS@@", words_css()).replace("@@FRAME@@", FRAME).replace("@@STRIP@@", STRIP)
css = head + body + "\n" + logo_css()

line = lambda text, rule: f"/* Jukefin {VERSION} extra: {text}. Built file. Load it after the theme. */\n{rule}\n"
files = {
    "jukefin.css": css + "\n" + covers_css(), "jukefin-no-covers.css": css,
    "extras/library-covers.css": line("library covers, for jukefin-no-covers.css", covers_css()),
    "extras/follow-system.css": line("light or dark like the device, as long as Jellyfin's own theme is not set to Light",
        ":root:root:root { color-scheme: light dark; }\n@media (prefers-color-scheme: light) {\n" + light_only.replace(':root[data-theme="light"]', ":root:root:root").replace("color-scheme: light;", "", 1) + "}"),
    "extras/small-libraries.css": line("libraries on the home page as a grid of small shortcuts", (root / "tools/small-libraries.css").read_text().replace("@@LIB@@", LIB)),
    "extras/narrow-library.css": line("Your Library as a narrow strip in large windows too", f'@media (min-width: 1280px) {{\n{FRAME}:not([data-juk-library="large"]) {{\n{STRIP}}}\n}}'),
    "extras/plain-background.css": line("no colour gradients", ":root:root:root { --juk-glow: 0; }"),
    **{f"extras/accent-{name}.css": accent_extra(name) for name in ACCENTS},
}
if __name__ == "__main__":
    for name, text in files.items():
        assert "@@" not in text, (name, re.findall(r"@@.{20}", text)[:3])
        (root / "theme" / name).write_text(text); print(f"theme/{name}  {len(text.encode()) / 1024:.0f} KB")
