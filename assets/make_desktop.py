#!/usr/bin/env python3
"""Draws desktop.svg, the banner of the profile README.

Text is turned into outlines, because GitHub shows SVGs without web fonts.
Needs PyGObject with Pango and cairo. Run: python3 assets/make_desktop.py
"""
import pathlib
import cairo
import gi
gi.require_version("Pango", "1.0")
gi.require_version("PangoCairo", "1.0")
from gi.repository import Pango, PangoCairo

W, H = 1000, 460
LOOP = 14  # seconds
INK, DIM = "#ffffff", "#8f9bb3"
BLUE, GREEN, YELLOW, RED = "#62a0ea", "#57e389", "#f8e45c", "#ff7b63"

LYRICS = ["Hey, I’m Arjun.", "When my computer is missing", "something, I build it."]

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


def tag(n, x, y=69):
    """The small number under an icon, matching the list in the README."""
    out.append(f'<path d="M{x} 49v5" stroke="{DIM}" stroke-width="1.5"/>')
    text(str(n), x, y, 14, "#c3cbdb", "Medium", "middle")


def ring(x, y, r, part, colour):
    c = 2 * 3.14159 * r
    out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="#ffffff2e" stroke-width="3"/>'
               f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{colour}" stroke-width="3" '
               f'stroke-linecap="round" stroke-dasharray="{c * part:.1f} {c:.1f}" '
               f'transform="rotate(-90 {x} {y})"/>')


out.append(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">
<style>
@media (prefers-reduced-motion: no-preference) {{
  .w {{ animation: sing {LOOP}s linear infinite backwards }}
  .n {{ animation: arrive {LOOP}s ease-out infinite backwards }}
  .e {{ animation: beat 1.1s ease-in-out infinite alternate; transform-box: fill-box; transform-origin: bottom }}
  @keyframes sing {{ 0% {{ opacity: 0 }} 2.5%, 72% {{ opacity: 1 }} 76%, 100% {{ opacity: 0 }} }}
  @keyframes arrive {{ 0%, 40% {{ opacity: 0; transform: translateY(24px) }} 43%, 90% {{ opacity: 1; transform: none }} 93%, 100% {{ opacity: 0; transform: none }} }}
  @keyframes beat {{ from {{ transform: scaleY(.3) }} to {{ transform: scaleY(1) }} }}
}}
</style>
<clipPath id="c"><rect width="{W}" height="{H}" rx="16"/></clipPath>
<g clip-path="url(#c)">
<rect width="{W}" height="{H}" fill="#14233f"/>
<path fill="#19305a" d="M0 330 L300 150 L560 300 L820 120 L1000 220 V460 H0Z"/>
<path fill="#1d3b70" d="M0 420 L210 290 L470 420 L700 270 L1000 400 V460 H0Z"/>
<path fill="#224786" d="M0 460 L130 395 L330 460Z M560 460 L790 360 L1000 440 V460Z"/>
<rect width="{W}" height="46" fill="#0b0d12"/>''')

# 1 workspace previews
for i, x in enumerate((18, 50, 82)):
    on = i == 0
    out.append(f'<rect x="{x}" y="14" width="27" height="18" rx="4" fill="{"#ffffff40" if on else "#ffffff1c"}" '
               f'stroke="{INK if on else "none"}" stroke-width="1.5"/>')
out.append(f'<rect x="22" y="18" width="10" height="10" rx="2" fill="{BLUE}"/><rect x="34" y="18" width="7" height="10" rx="2" fill="{YELLOW}"/>'
           '<rect x="54" y="18" width="19" height="10" rx="2" fill="#ffffff55"/>')
tag(1, 63)

# 2 now playing
out.append('<rect x="126" y="8" width="172" height="30" rx="15" fill="#ffffff1f"/>')
for i, (h, delay) in enumerate(((10, 0), (16, .4), (8, .75), (13, .2))):
    out.append(f'<rect class="e" style="animation-delay:-{delay}s" x="{141 + i * 5}" y="{31 - h}" width="3" height="{h}" rx="1.5" fill="{GREEN}"/>')
text("git push it real good", 167, 28, 12.5)
tag(2, 212)

# 3 lyrics
out.append(f'<path d="M314 16h20M314 23h14M314 30h18" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>')
out.append(f'<path d="M314 23h7" stroke="{YELLOW}" stroke-width="2.6" stroke-linecap="round"/>')
tag(3, 324)

# 4 motivation quotes
text("“One more commit.”", 500, 28.5, 15, INK, "Medium", "middle")
tag(4, 500)

# 5 quick notes
out.append(f'<rect x="647" y="15" width="17" height="17" rx="4" fill="none" stroke="{INK}" stroke-width="2"/>'
           f'<path d="M651.500 23.500l3.500 3.500 6-7" fill="none" stroke="{GREEN}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>')
tag(5, 655.5)

# 6 audio battery
out.append('<rect x="684" y="8" width="88" height="30" rx="15" fill="#ffffff1f"/>')
ring(703, 23, 8.5, .86, GREEN)
ring(728, 23, 8.5, .62, GREEN)
ring(753, 23, 8.5, .31, YELLOW)
tag(6, 728)

# 7 system monitor
out.append(f'<path d="M790.500 30a11 11 0 1 1 19 0" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round"/>'
           f'<path d="M800 25l5-6" stroke="{RED}" stroke-width="2.6" stroke-linecap="round"/>')
tag(7, 800)

# 8 Claude and Codex usage
for i, (h, c) in enumerate(((7, GREEN), (12, YELLOW), (17, RED))):
    out.append(f'<rect x="{827 + i * 7}" y="{32 - h}" width="4.500" height="{h}" rx="1.500" fill="{c}"/>')
tag(8, 836)

# 9 keep awake
rays = "".join(f'<path d="M872 12.500v2.500" transform="rotate({a} 872 23)"/>' for a in range(0, 360, 45))
out.append(f'<circle cx="872" cy="23" r="4.800" fill="{YELLOW}"/><g stroke="{YELLOW}" stroke-width="2.200" stroke-linecap="round">{rays}</g>')
tag(9, 872)

# 10 input lock
out.append(f'<rect x="900" y="21" width="16" height="12" rx="3" fill="{INK}"/>'
           f'<path d="M903.500 21v-3a4.500 4.500 0 0 1 9 0v3" fill="none" stroke="{INK}" stroke-width="2.400"/>')
tag(10, 908)

# 11 voice type
out.append(f'<rect x="940.500" y="12" width="7" height="13" rx="3.500" fill="{INK}"/>'
           f'<path d="M937 21.500a7 7 0 0 0 14 0M944 28.500v4" fill="none" stroke="{INK}" stroke-width="2.200" stroke-linecap="round"/>'
           f'<circle cx="970" cy="23" r="4" fill="{RED}"/>')
tag(11, 944)

# the intro, sung
start, size = 0.4, 56
for row, line in enumerate(LYRICS):
    words = line.split(" ")
    space = outline("a b", size, "Bold")[1] - outline("ab", size, "Bold")[1]
    shapes = [outline(w, size, "Bold") for w in words]
    x = (W - sum(w for _, w in shapes) - space * (len(words) - 1)) / 2
    y = 156 + row * 72
    for d, w in shapes:
        out.append(f'<g transform="translate({x:.1f} {y})"><path fill="#ffffff" fill-opacity=".34" d="{d}"/>'
                   f'<path class="w" style="animation-delay:{start:.2f}s" fill="{YELLOW if row == 2 else INK}" d="{d}"/></g>')
        x += w + space
        start += 0.36
    start += 0.35

# 12 iPhone notification
out.append('<g class="n"><rect x="305" y="352" width="390" height="76" rx="18" fill="#0b0d12" fill-opacity=".92"/>'
           f'<rect x="323" y="368" width="26" height="44" rx="6" fill="none" stroke="{INK}" stroke-width="2.400"/>'
           f'<path d="M332 373.500h8" stroke="{INK}" stroke-width="2.400" stroke-linecap="round"/>')
text("iPhone", 366, 383, 14, DIM, "Medium")
text("now", 640, 383, 14, DIM, "Regular", "end")
text("Someone’s reading your profile", 366, 407, 17, INK, "Medium")
out.append('<circle cx="668" cy="378" r="11" fill="#ffffff26"/>')
text("12", 668, 383, 13, INK, "Medium", "middle")
out.append("</g></g></svg>")

path = pathlib.Path(__file__).with_name("desktop.svg")
path.write_text("\n".join(out))
print(path, path.stat().st_size // 1024, "KB")
