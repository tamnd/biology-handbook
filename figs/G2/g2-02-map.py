"""G2, Chapter 2, fig:g2-02-map. The seven sections of the chapter in three rows."""

import numpy as np

from _g2_02 import FAINT, GREY, STRAND, fill, inch, part, paint, PAIR, rung, say, tube_items, w
from bhb.figlib import figure

W, H = w(1), 3.50
BW, BH = 1.55, 0.98


def twist(c, x, y, high, r, pitch, width=2.6, shift=3 / 8):
    items = []
    for j, s in enumerate((0.0, shift * pitch)):
        z = np.linspace(0, high, 90)
        t = 2 * np.pi * (z - s) / pitch
        items += tube_items(np.stack([x + r * np.sin(t), y + z, r * np.cos(t)], axis=1), STRAND[j], width, 0.9)
    paint(c, items)


@figure("g2-02-map", size=(W, H), aspect="equal",
        alt=("A map with seven numbered boxes in three rows. First row, clues: 1 equal amounts and 2 a pattern of spots. Second row, the "
        "model: 3 pairs of one width, 4 two directions, 5 two grooves. Third row, what follows: 6 heat parts them and 7 room for "
        "messages. Arrows lead from the first row to the second and from the second to the third."))
def chapter_map(c):
    inch(c, W, H)
    ys = (2.48, 1.26, 0.04)
    cells = ((0, 1.15, "1  equal amounts"), (0, 2.90, "2  a pattern of spots"), (1, 0.12, "3  pairs"), (1, 1.87, "4  two directions"), (1, 3.62, "5  two grooves"),
             (2, 1.15, "6  heat parts them"), (2, 2.90, "7  room for messages"))
    at = []
    for row, x, words in cells:
        y = ys[row]
        c.rounded_rect(x, y, x + BW, y + BH, 0.08, fill="white", color="muted", width=0.9)
        say(c, x + BW / 2, y + 0.14, words)
        at.append((x + BW / 2, y + 0.60))
    for y in (ys[0], ys[1]):
        c.arrow((W / 2, y - 0.03), (W / 2, y - 0.21), color="ink", width=1.4)
    # 1 equal amounts
    x, y = at[0]
    for i, (b, h) in enumerate((("A", 0.44), ("T", 0.44), ("G", 0.27), ("C", 0.27))):
        a = x - 0.52 + 0.27 * i
        c.path([(a, y - 0.24), (a + 0.21, y - 0.24), (a + 0.21, y - 0.24 + h), (a, y - 0.24 + h)], closed=True, fill=fill(b), color=fill(b), width=0.3)
        c.text((a + 0.105, y - 0.24 + h / 2), r"\strut " + b, pos="center")
    # 2 the cross
    x, y = at[1]
    for l in range(-5, 6):
        if abs(l) == 4:
            continue
        for s in ((-1, 1) if l else (0,)):
            c.path(np.array([(x + s * 0.075 * abs(l) + dx, y + 0.052 * l + dy) for dx, dy in ((-0.055, 0), (0, 0.016), (0.055, 0), (0, -0.016))]), closed=True, fill="ink", color="ink", width=0.8)
    # 3 pairs
    x, y = at[2]
    rung(c, x - 0.45, y + 0.12, "A", 0.90, 0.19)
    rung(c, x - 0.45, y - 0.12, "G", 0.90, 0.19)
    # 4 directions
    x, y = at[3]
    c.arrow((x - 0.50, y + 0.13), (x + 0.50, y + 0.13), color=STRAND[0], width=3.0)
    c.arrow((x + 0.50, y - 0.13), (x - 0.50, y - 0.13), color=STRAND[1], width=3.0)
    # 5 grooves: a helix that lies along the page
    x, y = at[4]
    items = []
    for j, s in enumerate((0.0, 3 / 8)):
        u = np.linspace(-0.62, 0.62, 140)
        t = 2 * np.pi * (u / 0.72 - s)
        items += tube_items(np.stack([x + u, y - 0.20 * np.cos(t + 0.4), 0.20 * -np.sin(t + 0.4)], axis=1), STRAND[j], 3.2, 0.9)
    paint(c, items)
    # 6 a melting curve
    x, y = at[5]
    u = np.linspace(-0.5, 0.5, 60)
    c.path([(x - 0.52, y + 0.26), (x - 0.52, y - 0.24), (x + 0.55, y - 0.24)], color="muted", width=0.9)
    c.path(np.column_stack([x + u, y - 0.16 + 0.34 / (1 + np.exp(-18 * u))]), color="ink", width=2.0)
    # 7 letters
    x, y = at[6]
    for i, b in enumerate("GATTACA"):
        a = x - 0.665 + 0.19 * i
        c.path([(a, y - 0.12), (a + 0.17, y - 0.12), (a + 0.17, y + 0.12), (a, y + 0.12)], closed=True, fill=fill(b), color=fill(b), width=0.3)
        c.text((a + 0.085, y), r"\strut " + b, pos="center")
