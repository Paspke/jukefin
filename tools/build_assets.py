"""Draws the logo files, the icons and the login background in assets/.
Usage: python tools/build_assets.py [accent]   Needs: pillow, playwright (playwright install chromium)"""
import io, pathlib, shutil, sys
from PIL import Image
from playwright.sync_api import sync_playwright
from build_theme import ACCENTS, COVERS, LOGO_WIDTH, PATTERNS, mark, wordmark

root = pathlib.Path(__file__).resolve().parent.parent / "assets"
name = sys.argv[1] if len(sys.argv) > 1 else "green"
colour = ACCENTS[name][0]   # the accent on dark ground
doc = lambda w, h, body: f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w:g} {h:g}">{body}</svg>\n'
tile = lambda r: doc(100, 100, f'<rect width="100" height="100" rx="{r}" fill="#121212"/><path fill="{colour}" d="{mark(20, 20, .6)}"/>')

files = {
    "logo/jukefin-logo.svg": doc(round(LOGO_WIDTH), 100, f'<g fill="#fff">{wordmark()}</g>'),          # for dark ground
    "logo/jukefin-logo-light.svg": doc(round(LOGO_WIDTH), 100, f'<g fill="#121212">{wordmark()}</g>'),  # for light ground
    "logo/jukefin-symbol.svg": doc(100, 100, f'<path fill="{colour}" d="{mark()}"/>'),
    "favicon/favicon.svg": tile(24),
}


def login():
    """A wall of record sleeves, turned and dimmed. No logo, the sign-in card has its own"""
    sleeves, size, gap = [(p, look[1], look[2], look[0]) for *_, look, p in [(c[0], c[3:7], c[7]) for c in COVERS]], 300, 24
    body = ""
    for row in range(-3, 6):
        for col in range(-3, 9):
            pattern, sleeve, paint, ground = sleeves[(col * 4 + row * 7) % len(sleeves)]
            x, y = col * (size + gap) + (row % 2) * 90, row * (size + gap)
            body += f'<g transform="translate({x} {y}) scale({size / 560:.4f})" clip-path="url(#c)"><path fill="{ground}" d="M-280-280h560v560h-560z"/>{PATTERNS[pattern](sleeve, paint)}</g>'
    return doc(1920, 1080, '<defs><clipPath id="c"><rect x="-280" y="-280" width="560" height="560" rx="18"/></clipPath>'
               f'<linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{colour}" stop-opacity=".1"/><stop offset=".5" stop-color="#000" stop-opacity=".25"/><stop offset="1" stop-color="#000" stop-opacity=".9"/></linearGradient></defs>'
               f'<path d="M0 0h1920v1080H0z"/><g opacity=".34" transform="translate(420 -60) rotate(18)">{body}</g><path fill="url(#g)" d="M0 0h1920v1080H0z"/>')


for f, text in files.items(): (root / f).write_text(text)
with sync_playwright() as p:
    b = p.chromium.launch()

    def png(text, w, h):
        g = b.new_page(viewport={"width": w, "height": h}); g.set_content(f'<body style="margin:0">{text.replace("<svg ", f"<svg width={w} height={h} style=display:block ", 1)}'); data = g.screenshot(omit_background=True); g.close()
        return Image.open(io.BytesIO(data))

    png(files["logo/jukefin-logo.svg"], round(LOGO_WIDTH) * 3, 300).save(root / "logo/jukefin-logo.png", optimize=True)
    for s in (72, 114, 144, 180, 512): png(tile(0), s, s).convert("RGB").save(root / f"favicon/touchicon{s}.png", optimize=True)   # full ground, every system cuts its own shape
    png(tile(24), 256, 256).save(root / "favicon/favicon.ico", sizes=[(16, 16), (32, 32), (48, 48), (64, 64)])
    png(login(), 1920, 1080).convert("RGB").quantize(256, dither=Image.Dither.NONE).save(root / "branding/jukefin-login.png", optimize=True)
    b.close()
