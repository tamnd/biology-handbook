"""M2, Chapter 15, fig:m2-15-night-and-week. Who feeds whom after one night and after one week."""

import numpy as np
from _m2_15 import brain, card, fat_cells, inch, liver, muscle, red_cells
from bhb.figlib import figure, tint

SUGAR, FAT, NITROGEN = "series1", "series3", "series4"
FATTY, LIVER, BRAIN, MUSCLE, RED = (0.45, 2.3), (1.27, 1.42), (2.12, 2.33), (0.45, 0.42), (2.12, 0.42)


def way(c, x, p, q, side=0.0, a=0.0, b=1.0, **kw):
    """An arrow along the line from p to q, moved to its left by `side`, from the share a to the share b of the way."""
    p, q = np.asarray(p, float) + (x, 0), np.asarray(q, float) + (x, 0)
    d = q - p
    n = np.array([-d[1], d[0]]) / np.hypot(*d) * side
    c.path([p + a * d + n, p + b * d + n], arrow="->", **kw)


def panel(c, x, title, week):
    card(c, x, 0, x + 2.6, 3.06)
    c.text((x + 1.3, 2.92), rf"\textbf{{{title}}}")
    for icon, p, s in ((fat_cells, FATTY, 0.8), (brain, BRAIN, 0.85), (liver, LIVER, 0.85), (muscle, MUSCLE, 0.95), (red_cells, RED, 0.95)):
        icon(c, (p[0] + x, p[1]), s)
    thin, sugar, fatty = 0.9, 2.4 if week else 4.4, 4.4 if week else 2.4
    way(c, x, FATTY, LIVER, 0.0, 0.30, 0.68, color=FAT, width=fatty)
    way(c, x, FATTY, MUSCLE, 0.0, 0.33, 0.86, color=FAT, width=fatty)
    way(c, x, LIVER, BRAIN, 0.06 if week else 0.0, 0.30, 0.72, color=SUGAR, width=sugar)
    way(c, x, LIVER, MUSCLE, -0.07 if week else 0.0, 0.32, 0.76, color=SUGAR, width=1.6 if week else 2.8)
    way(c, x, LIVER, RED, 0.06, 0.30, 0.74, color=SUGAR, width=2.0)
    way(c, x, RED, LIVER, 0.09, 0.27, 0.68, color="muted", width=thin)
    way(c, x, MUSCLE, LIVER, -0.14, 0.24, 0.66, color=NITROGEN, width=thin)
    if week:
        way(c, x, LIVER, BRAIN, -0.1, 0.30, 0.72, color=FAT, width=3.6, dash="densely dashed")
        way(c, x, LIVER, MUSCLE, 0.05, 0.32, 0.76, color=FAT, width=2.8, dash="densely dashed")
    a, b, y = x + 1.92, x + 2.3, 1.3
    c.polygon([(a, y), (b, y), (b, y + (0.03 if week else 0.17)), (a, y + (0.03 if week else 0.17))], fill=tint(SUGAR, 0.4), color=None)
    c.path([(a, y + 0.34), (a, y), (b, y), (b, y + 0.34)], color="ink", width=1.2)
    c.text(((a + b) / 2, y - 0.13), "glycogen")
    for words, p in (("fat tissue", (0.45, 2.64)), ("brain", (2.12, 2.64)), ("muscle", (0.45, 0.17)), ("red cells", (2.12, 0.17))):
        c.text((x + p[0], p[1]), words)
    c.text((x + 0.83, 1.42), "liver", pos="left")


@figure(
    "m2-15-night-and-week",
    size=(5.35, 3.58),
    alt=(
        "Two panels with the same five places: fat tissue, liver, brain, muscle and red cells. After one night: the liver sends"
        " glucose, about 240 grams a day, to brain, muscle and red cells; fat tissue sends fatty acids to liver and muscle; the"
        " store of glycogen in the liver is half empty. After one week: the arrow of glucose is thinner; a new wide arrow of"
        " ketone bodies runs from the liver to brain and muscle; the arrow of fatty acids is wider; the store of glycogen is"
        " nearly empty; a thin arrow of amino acids runs from muscle to liver in both."
    ))
def night_and_week(c):
    inch(c)
    panel(c, 0, "after one night", False)
    panel(c, 2.73, "after one week", True)
    x = 0.0
    for words, col, dash, wide, step in (("glucose", SUGAR, "solid", 2.6, 0.97), ("fatty acids", FAT, "solid", 2.6, 1.15), ("ketone bodies", FAT, "densely dashed", 2.6, 1.32),
                                         ("amino acids", NITROGEN, "solid", 1.0, 1.2), ("lactate", "muted", "solid", 1.0, 0)):
        c.segment((x, -0.2), (x + 0.24, -0.2), color=col, width=wide, dash=dash)
        c.text((x + 0.26, -0.2), words, pos="right")
        x += step
