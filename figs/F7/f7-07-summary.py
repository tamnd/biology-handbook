"""F7, Chapter 7, fig:f7-07-summary. The four ideas of the chapter."""

import numpy as np
from _f7_07 import CODE, DARK, PALE, SHADE, blob, card, coated, glow, inch, tint, wave  # noqa: F401
from bhb.figlib import figure

W, H = 1.29, 2.0


def net(c, x):
    for i in range(7):
        for j in range(10):
            c.circle((x - 0.45 + 0.15 * i, 0.5 - 0.14 * j), 0.018, fill=SHADE, color=None)
    for dx, y, long in ((-0.3, -0.3, 0.3), (0.0, 0.15, 0.5), (0.3, 0.55, 0.85)):
        c.path(wave(x + dx, y, long, 0.05, 0.28, -90.0), color="dna", width=2.0)


def ladder(c, x):
    c.rounded_rect(x - 0.42, -0.8, x + 0.42, 0.52, 0.03, fill=DARK, color="ink", width=0.8)
    for y in (0.36, 0.2, 0.02, -0.18, -0.36, -0.64):
        glow(c, x - 0.2, y, 0.8, 0.3, 0.06)
    glow(c, x + 0.2, -0.25, 1.0, 0.3, 0.06)


def coat(c, x):
    blob(c, x - 0.22, 0.32, 0.19, tint("series1", 0.45), "series1", 4)
    blob(c, x + 0.25, 0.32, 0.12, tint("series3", 0.45), "series3", 2)
    c.arrow((x, 0.08), (x, -0.16), color="ink", width=1.2)
    coated(c, x - 0.45, -0.36, 0.9, 2.0)
    coated(c, x - 0.45, -0.66, 0.42, 2.0, "series3")


def lanes(c, x):
    c.rounded_rect(x - 0.54, -0.8, x + 0.54, 0.52, 0.03, fill=DARK, color="ink", width=0.8)
    for k, bands in enumerate(((0.36, 0.2, 0.02, -0.18, -0.36, -0.64), (), (0.1,), (-0.24,), (-0.24,))):
        for y in bands:
            glow(c, x - 0.42 + 0.21 * k, y, 0.9, 0.17, 0.055)


@figure(
    "f7-07-summary",
    size=(5.32, 2.2),
    alt=(
        "Four panels. The net sorts: three threads of DNA among dots, the shortest one lowest. The ladder measures: a gel with a ladder "
        "and one band beside it. The coat makes equal: two folded proteins become two straight chains with charged coats. The "
        "controls speak: a gel with a ladder, an empty lane, and three lanes with one band each."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("The net", net), ("The ladder", ladder), ("The coat", coat), ("The lanes", lanes))):
        x = k * (W + 0.05)
        card(c, x - W / 2, -0.92, x + W / 2, -0.92 + H)
        c.text((x, -0.92 + H - 0.17), r"\strut\textbf{" + title + "}")
        draw(c, x)
