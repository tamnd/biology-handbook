"""M1, Chapter 15, fig:m1-15-atcase-curves. The two-state model for ATCase with the ratios of the text: the rate against
aspartate, and the share of the relaxed form before aspartate binds."""

import numpy as np
from _m1_15 import inch, lines
from bhb.figlib import MAIN, figure, tint

RATIOS = ((2, "series1", "with ATP"), (7, "series2", "neither"), (35, "series3", "with CTP"))
# the ratio of tense to relaxed enzyme with nothing bound, with carbamoyl phosphate, and with ATP or CTP beside it
BARS = (("nothing|bound", 250, "muted", "0.4"), ("carbamoyl|phosphate", 7, "series2", "12.5"),
        ("with|ATP", 2, "series1", "33"), ("with|CTP", 35, "series3", "2.8"))


@figure("m1-15-atcase-curves", size=(5.29, 2.75), panels=2, ratios=(1.12, 1),
        alt="Two graphs. In a, the rate from 0 to 1 rises with aspartate from 0 to 4 in three S-shaped curves. The left"
            " curve is with ATP, the middle one with neither, the right one with CTP. They lie far apart at 0.5 and 1"
            " and come together at 4. In b, four bars show the share of relaxed enzyme: nothing bound 0.4 percent,"
            " carbamoyl phosphate 12.5, with ATP 33, with CTP 2.8.")
def draw(a, b):
    inch(a)
    w, h = 1.95, 1.75
    a.path([(0, h), (0, 0), (w, 0)], color="ink", width=0.8)
    for v in range(5):
        a.path([(v * w / 4, 0), (v * w / 4, -0.05)], color="ink", width=0.8)
        a.text((v * w / 4, -0.06), str(v), pos="below", gap=0)
    for v, word in ((0, "0"), (0.5, "0.5"), (1, "1")):
        a.path([(0, v * h), (-0.05, v * h)], color="ink", width=0.8)
        a.text((-0.07, v * h), word, pos="left", gap=0)
    x = np.linspace(0, 4, 161)
    for ratio, color, _ in RATIOS:
        y = x * (1 + x) ** 5 / (ratio + (1 + x) ** 6)
        a.path([(p * w / 4, q * h) for p, q in zip(x, y, strict=True)], color=color, width=1.6, layer=MAIN)
    a.text((0, h + 0.05), "rate", pos="above", size="small", gap=0)
    a.text((w / 2, -0.25), "aspartate", pos="below", size="small", gap=0)
    for i, (_, color, word) in enumerate(RATIOS):
        y0 = 0.62 - 0.2 * i
        a.path([(1.02, y0), (1.22, y0)], color=color, width=1.6)
        a.text((1.26, y0), word, pos="right", gap=0)
    inch(b)
    w, top = 2.2, 40
    b.path([(0, h), (0, 0), (w, 0)], color="ink", width=0.8)
    for v in (0, 10, 20, 30, 40):
        b.path([(0, v * h / top), (-0.05, v * h / top)], color="ink", width=0.8)
        b.text((-0.07, v * h / top), str(v), pos="left", gap=0)
    b.text((0, h + 0.05), r"relaxed form (\%)", pos="above right", size="small", gap=0)
    for i, (word, ratio, color, value) in enumerate(BARS):
        p, y = 0.3 + 0.54 * i, 100 / (1 + ratio) * h / top
        b.path([(p - 0.15, 0), (p + 0.15, 0), (p + 0.15, y), (p - 0.15, y)], closed=True, color=color, width=0.8,
               fill=tint(color, 0.45))
        b.text((p, y + 0.03), value, pos="above", gap=0)
        lines(b, (p, -0.06), word, pos="below", gap=0)
