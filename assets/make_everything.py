#!/usr/bin/env python3
"""Draws everything.svg, the banner of the profile README.

Text is turned into outlines, because GitHub shows SVGs without web fonts.
Needs PyGObject with Pango and cairo. Run: python3 assets/make_everything.py
"""
import pathlib
import cairo
import gi
gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

W, H = 1000, 460
INK, DIM = "#ffffff", "#8f9bb3"
BLUE, GREEN, YELLOW, RED = "#62a0ea", "#57e389", "#f8e45c", "#ff7b63"

ctx = cairo.Context(cairo.SVGSurface(None, W, H))
out = []


def outline(s, size, weight="Regular"):
    """(path data with the baseline at 0,0, advance width) for a string."""
    layout = PangoCairo.create_layout(ctx)
    font = Pango.FontDescription(f"Adwaita Sans {weight}")
    font.set_absolute_size(size * Pango.SCALE)
    layout.set_font_description(font)
    layout.set_text(s, -1)
    ctx.new_path()
    ctx.move_to(0, -layout.get_baseline() / Pango.SCALE)
    PangoCairo.layout_path(ctx, layout)
    d = []
    for kind, p in ctx.copy_path():
        d.append("MLCZ"[kind] + " ".join(f"{v:.1f}" for v in p))
    return "".join(d), layout.get_size()[0] / Pango.SCALE


def text(s, x, y, size, fill=INK, weight="Regular", anchor="start"):
    d, w = outline(s, size, weight)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    out.append(f'<path transform="translate({x:.1f} {y})" fill="{fill}" d="{d}"/>')


def rect(x, y, w, h, r, fill, more=""):
    out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" {more}/>')


def line(d, colour, width=2.4, more=""):
    out.append(f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round" {more}/>')


FLOOR = 396
CARD, EDGE = "#0b0d12", "#3a4a6b"

out.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>
@media (prefers-reduced-motion: no-preference) {{
  .e {{ animation: beat 1.1s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: bottom }}
  .s {{ animation: turn 60s linear infinite; transform-origin: 0 0 }}
  .d {{ stroke-dasharray: 160; animation: draw 7s ease-out infinite }}
  .t {{ animation: tick 6s linear infinite backwards }}
  .c {{ animation: say 8s linear infinite backwards }}
  .p {{ animation: bob 3.4s ease-in-out infinite alternate }}
  @keyframes beat {{ from {{ transform: scaleY(.3) }} to {{ transform: scaleY(1) }} }}
  @keyframes turn {{ to {{ transform: rotate(360deg) }} }}
  @keyframes draw {{ 0% {{ stroke-dashoffset: 160 }} 45%, 100% {{ stroke-dashoffset: 0 }} }}
  @keyframes tick {{ 0% {{ opacity: 0 }} 6%, 100% {{ opacity: 1 }} }}
  @keyframes say {{ 0% {{ opacity: 0 }} 4%, 90% {{ opacity: 1 }} 96%, 100% {{ opacity: 0 }} }}
  @keyframes bob {{ from {{ transform: translateY(3px) }} to {{ transform: translateY(-5px) }} }}
}}
</style>
<clipPath id="all"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<g clip-path="url(#all)">
<rect width="{W}" height="{H}" fill="#14233f"/>
<path fill="#19305a" d="M0 330 L300 150 L560 300 L820 120 L1000 220 V460 H0Z"/>
<path fill="#1d3b70" d="M0 420 L210 290 L470 420 L700 270 L1000 400 V460 H0Z"/>
<rect y="{FLOOR}" width="{W}" height="{H - FLOOR}" fill="#0f1a30"/>''')

text("Hey, I’m Arjun.", W / 2, 86, 54, INK, "Bold", "middle")
text("I build everything.", W / 2, 154, 60, YELLOW, "Bold", "middle")

# the web: a page in a browser
x, y = 34, 262
rect(x, y, 176, FLOOR - y, 10, "#f4f6fb")
out.append(f'<path d="M{x} {y + 26}v-16a10 10 0 0 1 10-10h156a10 10 0 0 1 10 10v16z" fill="{CARD}"/>')
for i, c in enumerate((RED, YELLOW, GREEN)):
    out.append(f'<circle cx="{x + 14 + i * 11}" cy="{y + 13}" r="3.5" fill="{c}"/>')
rect(x + 50, y + 6, 114, 14, 7, "#ffffff26")
text("betterapply.work", x + 58, y + 16.5, 9.5, "#dfe5f2")
rect(x + 14, y + 40, 62, 80, 4, "#ffffff", 'stroke="#c9d2e4" stroke-width="1.5"')
rect(x + 22, y + 49, 28, 5, 2.5, "#14233f")
for i, w in enumerate((44, 38, 44, 30, 42, 34)):
    rect(x + 22, y + 62 + i * 8.5, w, 3.5, 1.7, "#b9c4da")
for i, w in enumerate((46, 38, 50)):
    line(f"M{x + 90} {y + 53 + i * 24}l4 4 7-8", "#2ea36a", 3, f'class="t" style="animation-delay:{.5 + i * .5}s"')
    rect(x + 108, y + 49 + i * 24, w, 6, 3, "#8f9bb3")

# the desktop: a music player on a screen
x, y = 236, 236
rect(x + 74, FLOOR - 24, 28, 24, 0, "#27365a")
rect(x + 50, FLOOR - 7, 76, 7, 3.5, "#3a4a6b")
rect(x, y, 176, 136, 10, CARD, f'stroke="{EDGE}" stroke-width="3"')
rect(x + 14, y + 16, 66, 66, 8, "#7a4bd0")
out.append(f'<circle cx="{x + 47}" cy="{y + 49}" r="19" fill="#ffffff2b"/><circle cx="{x + 47}" cy="{y + 49}" r="6" fill="{YELLOW}"/>')
text("git push it", x + 92, y + 34, 13, INK, "Bold")
text("real good", x + 92, y + 51, 11.5, DIM)
for i, (h, delay) in enumerate(((10, 0), (18, .4), (8, .75), (22, .2), (13, .55), (17, .9), (9, .3))):
    out.append(f'<rect class="e" style="animation-delay:-{delay}s" x="{x + 92 + i * 9}" y="{y + 82 - h}" width="5" height="{h}" rx="2.5" fill="{GREEN}"/>')
rect(x + 14, y + 98, 148, 4, 2, "#ffffff2b")
rect(x + 14, y + 98, 61, 4, 2, GREEN)
out.append(f'<path d="M{x + 83} {y + 111}l11 6.500-11 6.500z" fill="{INK}"/>')

# phones: a price chart
x, y = 446, 246
rect(x, y, 82, FLOOR - y, 14, CARD, f'stroke="{EDGE}" stroke-width="3"')
rect(x + 29, y + 8, 24, 5, 2.5, "#ffffff3a")
text("BTC", x + 12, y + 34, 11, DIM, "Medium")
text("+4.2%", x + 12, y + 51, 15, GREEN, "Bold")
line(f"M{x + 11} {y + 92}l9-6 8 5 9-14 9 6 9-15 8 4 8-13", GREEN, 2.6, 'class="d"')
for i, c in enumerate((BLUE, YELLOW)):
    out.append(f'<circle cx="{x + 17}" cy="{y + 112 + i * 17}" r="5" fill="{c}"/>')
    rect(x + 28, y + 109 + i * 17, 22, 5, 2.5, "#ffffff55")
    rect(x + 58, y + 109 + i * 17, 13, 5, 2.5, GREEN if i == 0 else RED)

# hardware: a watch
x, y = 612, 322
out.append(f'<path d="M{x - 24} {FLOOR}l5-34h38l5 34zM{x - 24} {y - 74}l5 34h38l5-34a5 5 0 0 0-5-5h-38a5 5 0 0 0-5 5z" fill="#d9643a"/>')
rect(x - 40, y - 46, 80, 92, 22, CARD, f'stroke="{EDGE}" stroke-width="3"')
rect(x + 42, y - 9, 6, 18, 3, EDGE)
for a in range(0, 360, 30):
    out.append(f'<path d="M0-29v{5 if a % 90 else 8}" transform="translate({x} {y}) rotate({a})" stroke="{INK if a % 90 == 0 else DIM}" stroke-width="2" stroke-linecap="round"/>')
out.append(f'<g transform="translate({x} {y})" stroke-linecap="round"><path d="M0 0L-10-10" stroke="{INK}" stroke-width="4"/><path d="M0 0L13-15" stroke="{INK}" stroke-width="3"/>'
           f'<path class="s" d="M0 5V-24" stroke="{YELLOW}" stroke-width="1.600"/><circle r="3" fill="{YELLOW}"/></g>')

# AI: a film that writes its own subtitles
x, y = 690, 272
rect(x, y, 164, FLOOR - y, 10, "#2a1d4a", f'stroke="{EDGE}" stroke-width="3"')
out.append(f'<path d="M{x + 1.5} {y + 92}l44-38 30 24 34-34 53 44v26a8 8 0 0 1-8 8h-145a8 8 0 0 1-8-8z" fill="#4a3183"/><circle cx="{x + 126}" cy="{y + 28}" r="11" fill="{YELLOW}"/>')
rect(x + 17, y + 82, 130, 24, 6, "#000000b0")
a, b = "I wrote these", " myself"
wa = outline(a, 12.5, "Medium")[1]
left = x + 82 - (wa + outline(b, 12.5, "Medium")[1]) / 2
out.append('<g class="c" style="animation-delay:.6s">')
text(a, left, y + 98.5, 12.5, INK, "Medium")
out.append('</g><g class="c" style="animation-delay:1.7s">')
text(b, left + wa, y + 98.5, 12.5, YELLOW, "Medium")
out.append("</g>")

# extensions: a piece that fits in
x, y = 884, 312
out.append(f'<g class="p"><path transform="translate({x} {y})" fill="{BLUE}" d="M8 0h22a3 3 0 0 0 2.500-4.600a12 12 0 1 1 19 0A3 3 0 0 0 54 0h18a8 8 0 0 1 8 8v18a3 3 0 0 1-4.600 2.500a12 12 0 1 0 0 19A3 3 0 0 1 80 50v22a8 8 0 0 1-8 8H8a8 8 0 0 1-8-8V8a8 8 0 0 1 8-8z"/>'
           f'<path d="M{x + 17} {y + 42}l10 10 18-20" fill="none" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></g>')

for name, x in (("Web", 122), ("Desktop", 324), ("Mobile", 487), ("Hardware", 612), ("AI", 772), ("Extensions", 924)):
    text(name, x, 429, 16, "#c3cbdb", "Medium", "middle")
out.append("</g></svg>")

path = pathlib.Path(__file__).with_name("everything.svg")
path.write_text("\n".join(out))
print(path, path.stat().st_size // 1024, "KB")
