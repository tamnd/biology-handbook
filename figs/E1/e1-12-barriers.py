"""E1, Chapter 12, fig:e1-12-barriers (02-barriers-one-after-another.md). The share of the mixing that is left after each
barrier before the seed. Values from Ramsey, Bradshaw and Schemske 2003 (refs/ramsey2003.yaml)."""

import math

from _e1_12 import CODE, frame, sheet, w, words  # noqa: F401
from bhb.figlib import figure

PLACE, VISIT, POLLEN = 0.587, 0.976, {"lewisii": 0.708, "cardinalis": 0.958}
A = 1 - PLACE
B = A * (1 - VISIT)
LAST = {k: B * (1 - v) for k, v in POLLEN.items()}


@figure("e1-12-barriers", size=(w(1), 7.6 / 2.54), aspect="equal",
        alt="A graph with steps. The upright axis shows the share of the mixing that is left, from 1 down to 0.0001,"
            " with one line for each factor of ten. From left to right: no barrier, 1; different height, 0.41;"
            " different visitors, 0.0099; race of the pollen, 0.0029 for seeds on Mimulus lewisii, filled points, and"
            " 0.00042 for seeds on Mimulus cardinalis, hollow points. The largest step down is at the visitors.")
def barriers(c):
    sheet(c, 13.4, 7.6)
    f = frame(c, (0, 4), (-4, 0), (1.5, 1.1, 13.1, 6.6), [], [-4, -3, -2, -1, 0], yname="share of the mixing that is left",
              yticklabels=["0.0001", "0.001", "0.01", "0.1", "1"])
    lv = [0.0, math.log10(A), math.log10(B)]
    for k, v in enumerate(lv):
        c.segment(f(k + 0.1, v), f(k + 0.9, v), color="ink", width=1.6)
        if k < 2:
            c.arrow(f(k + 0.9, v - 0.02), f(k + 0.9, lv[k + 1] + 0.03), color="muted", width=1.0)
            c.segment(f(k + 0.9, lv[k + 1]), f(k + 1.1, lv[k + 1]), color="ink", width=1.6)
        c.point(f(k + 0.5, v), color="accent", r=3.4)
    for k, s in enumerate(("1", "0.41", "0.0099")):
        words(c, f(k + 0.5, 0)[0], f(0, lv[k])[1] - 0.36, s)
    xs = {"lewisii": 3.3, "cardinalis": 3.72}
    c.segment(f(2.9, lv[2]), f(3.72, lv[2]), color="ink", width=1.6)
    for name, x in xs.items():
        v = math.log10(LAST[name])
        c.arrow(f(x, lv[2] - 0.02), (f(x, v)[0], f(x, v)[1] + 0.16), color="muted", width=1.0)
        if name == "lewisii":
            c.point(f(x, v), color="accent", r=3.4)
        else:
            c.circle(f(x, v), 0.12, fill="white", color="accent", width=1.4)
    x, y = f(3.3, math.log10(LAST["lewisii"]))
    words(c, x - 0.16, y + 0.06, r"\textit{M. lewisii}", pos="left")
    words(c, x - 0.16, y - 0.34, "0.0029", pos="left")
    x, y = f(3.72, math.log10(LAST["cardinalis"]))
    words(c, x - 0.16, y - 0.0, r"\textit{M. cardinalis}", pos="left")
    words(c, x - 0.16, y - 0.4, "0.00042", pos="left")
    for k, s in enumerate(("no barrier", "different height", "different visitors", "race of the pollen")):
        words(c, f(k + 0.5, 0)[0], 0.65, s)
