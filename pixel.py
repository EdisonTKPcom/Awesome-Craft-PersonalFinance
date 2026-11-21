#!/usr/bin/env python3
"""Warm workshop pixel banner for Awesome Craft PersonalFinance. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "N": ["101", "111", "111", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.blink{animation:tw 1s steps(1) infinite}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
.coin{animation:coin 2.2s steps(3) infinite}
.coin2{animation:coin 2.6s steps(3) infinite .6s}
@keyframes coin{0%,100%{opacity:.7}50%{opacity:1}}
</style>
"""


def glyph(ch, x, y, col="#f4ead4"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Warm evening study, no brand marks
sky = ["#1a1410", "#241810", "#2e1c12", "#3a2214", "#4a2a16", "#5c3418", "#6e3e1a"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
# sunset band
r(0, 20, W, 2, "#d4924a")
r(0, 22, W, 2, "#a86a38")
# floor
r(0, 24, W, 10, "#2a1c14")
r(0, 24, W, 1, "#4a3020")
# floorboards
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT FINANCE"
tx, ty = 22, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#f4ead4")

# Distant window glow
r(8, 10, 10, 8, "#1c1410")
r(9, 11, 8, 6, "#e8b45a", "glow")
r(12, 11, 1, 6, "#1c1410")
r(9, 14, 8, 1, "#1c1410")

# House model on the left of the workbench
# roof
r(14, 16, 11, 1, "#6a3020")
r(15, 15, 9, 1, "#7a3a24")
r(16, 14, 7, 1, "#8a4428")
r(17, 13, 5, 1, "#9a4e2c")
r(18, 12, 3, 1, "#aa5830")
# walls
r(15, 17, 9, 7, "#d8c4a0")
r(15, 17, 9, 1, "#c8b090")
# door
r(18, 20, 3, 4, "#5a3020")
r(20, 21, 1, 1, "#e0a84a", "led")
# window on house
r(16, 18, 2, 2, "#7ec8c4", "glow2")
# chimney
r(22, 14, 2, 3, "#6a3020")
r(22, 13, 2, 1, "#3a2018")

# Workbench
r(28, 22, 56, 2, "#6a4630")
r(29, 24, 2, 6, "#4a3020")
r(81, 24, 2, 6, "#4a3020")
r(28, 22, 56, 1, "#8a6240")

# Open ledger / book
r(40, 17, 16, 5, "#f0e6d0")
r(48, 17, 1, 5, "#8a6240")  # spine fold
# ruled lines
for y in range(18, 22):
    r(41, y, 6, 1, "#d0c4b0")
    r(50, y, 5, 1, "#d0c4b0")
# a few "ink" marks
r(42, 18, 3, 1, "#2a2018")
r(51, 19, 2, 1, "#2a2018")
r(42, 20, 4, 1, "#2a2018")

# Coin stacks (no currency marks)
def coins(x, y, n, cls="coin"):
    for i in range(n):
        r(x, y - i, 4, 1, "#e0b44a" if i % 2 == 0 else "#c89430", cls if i == n - 1 else None)
        r(x, y - i, 1, 1, "#f4d878")

coins(60, 21, 4, "coin")
coins(66, 21, 6, "coin2")
coins(72, 21, 3, "coin")

# Small lamp
r(78, 16, 3, 1, "#d8c4a0")
r(79, 13, 1, 3, "#5a4030")
r(78, 12, 3, 1, "#f0d080", "glow3")
r(77, 13, 5, 2, "#f4e0a0", "glow")

# Calendar / 30-year hint: a small hanging slate with ticks, not typography
r(88, 10, 7, 8, "#3a2a22")
r(89, 11, 5, 1, "#c4844a")
for col in range(5):
    for row in range(4):
        r(89 + col, 13 + row, 1, 1, "#e0b44a" if (col + row) % 3 == 0 else "#5a4030", "led2" if row == 0 and col == 0 else None)

# Plant on the far right for a lived-in room
r(93, 20, 1, 4, "#4a3020")
r(92, 18, 3, 2, "#3d6a38", "glow2")
r(93, 17, 1, 1, "#4a7a40")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-personalfinance.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
