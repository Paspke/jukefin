"""Makes the small fonts inside the theme from the originals. Only needed to change them.
Usage: python tools/build_fonts.py Figtree.ttf MaterialSymbolsRounded.ttf MaterialSymbolsRounded.codepoints
Needs: fonttools, brotli.   Sources: github.com/google/fonts (ofl/figtree), github.com/google/material-design-icons (variablefont)"""
import json, pathlib, sys
from fontTools import subset
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

root = pathlib.Path(__file__).resolve().parent.parent
text_ttf, icons_ttf, codepoints = sys.argv[1:4]


def cut(font, unicodes, features):
    o = subset.Options(); o.layout_features = features; o.hinting = False; o.notdef_outline = True; o.name_IDs = [0, 1, 2, 13, 14]
    s = subset.Subsetter(o); s.populate(unicodes=unicodes); s.subset(font); return font


def save(font, name):
    font.flavor = "woff2"; font.save(root / "theme/fonts" / name); print(name, (root / "theme/fonts" / name).stat().st_size // 1024, "KB")


# Text: the weight stays variable, Latin and Latin Extended
latin = [*range(0x20, 0x7F), *range(0xA0, 0x180), 0x218, 0x219, 0x21A, 0x21B, *range(0x2010, 0x2028), 0x2030, 0x2032, 0x2033, 0x2039, 0x203A, 0x2044, 0x20AC, 0x2122, 0x2190, 0x2191, 0x2192, 0x2193, 0x2212, 0x2260, 0x2264, 0x2265, 0x1E9E]
save(cut(TTFont(text_ttf), latin, ["kern", "mark", "ccmp", "locl", "tnum"]), "text.woff2")

# Icons: Jellyfin addresses them with the code points of the older Material Icons. theme/fonts/icons.txt lists "code point, name"
new = {l.split()[0]: int(l.split()[1], 16) for l in open(codepoints)}
f = TTFont(icons_ttf)
wanted = [(int(a, 16), n) for a, n in (l.split() for l in open(root / "theme/fonts/icons.txt"))]
old = f.getBestCmap()
glyphs = {cp: old[new[n]] for cp, n in wanted if n in new}
missing = [n for cp, n in wanted if n not in new]
if missing: print("not in Material Symbols, the older icon stays:", *missing)
for t in f["cmap"].tables:
    if t.isUnicode(): t.cmap = {k: v for k, v in glyphs.items() if t.format == 12 or k < 0x10000}
del f["GSUB"]                                     # no ligatures: words in the markup fall through to Jellyfin's own icon font
f = cut(f, list(glyphs), [])
save(instancer.instantiateVariableFont(f, {"GRAD": 0, "opsz": 24, "wght": 500}), "icons.woff2")


# Outlines for the library covers and the wordmark, kept as text so that the theme builds without the large originals
def outline(font, glyphs, size, track=0):
    """SVG path of a line of glyphs, centred on (0, 0) for one glyph, else starting at x = 0 on the baseline"""
    gs = font.getGlyphSet(); k = size / font["head"].unitsPerEm; x = 0; pen = SVGPathPen(gs, lambda v: f"{v:.1f}".rstrip("0").rstrip("."))
    if len(glyphs) == 1:
        b = BoundsPen(gs); gs[glyphs[0]].draw(b); x0, y0, x1, y1 = b.bounds
        gs[glyphs[0]].draw(TransformPen(pen, (k, 0, 0, -k, -k * (x0 + x1) / 2, k * (y0 + y1) / 2))); return pen.getCommands(), k * (x1 - x0)
    for g in glyphs: gs[g].draw(TransformPen(pen, (k, 0, 0, -k, x, 0))); x += gs[g].width * k + track
    return pen.getCommands(), x


icons = "movie tv swords stacks sensors menu_book two_pager chat_bubble music_note music_video queue_music".split()
f = TTFont(icons_ttf); f = cut(f, [new[n] for n in icons], [])
f = instancer.instantiateVariableFont(f, {"FILL": 1, "GRAD": 0, "opsz": 48, "wght": 500}); cm = f.getBestCmap()
paths = {n: outline(f, [cm[new[n]]], 200)[0] for n in icons}
f = instancer.instantiateVariableFont(cut(TTFont(text_ttf), [ord(c) for c in "Jukefin"], []), {"wght": 800}); cm = f.getBestCmap()
paths["wordmark"], width = outline(f, [cm[ord(c)] for c in "Jukefin"], 100, -2.5)
paths["wordmark-width"] = round(width, 1)
(root / "tools/outlines.json").write_text(json.dumps(paths, indent=0)); print("tools/outlines.json")
