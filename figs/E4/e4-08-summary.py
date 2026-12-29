"""E4, Chapter 8, fig:e4-08-summary (summary.md). The chapter on one time line, 490 to 355 million years ago, over a curve of genera.

Ages of the bands: the chart of the International Commission on Stratigraphy. The curve: genera of animals found in each
epoch, data/E4/ordovician-genera/extract/epochs.csv, one dot in the middle of each epoch."""

import numpy as np

from _e4_08 import W, ampyx, cone, horn_coral, lamp_shell, rows, say, small_fish
from bhb.figlib import figure, tint

H = 3.58


def at(ma):
    return 0.50 + (490 - ma) / 135 * (W - 0.50 - 0.08)


@figure("e4-08-summary", size=(W, H), aspect="equal",
        alt="A time line from 490 to 355 million years ago with three periods, marks for the trilobites, the long shells, the first loss, the first jaws, the reefs and two later losses, and a curve of genera below.")
def summary(c):
    c.view(0, W, 0, H)
    lo, hi = 1.92, 2.12
    for a, b, t, k in ((486.85, 443.1, "Ordovician", 0.62), (443.1, 419.62, "Silurian", 0.78), (419.62, 358.86, "Devonian", 0.62)):
        c.polygon([(at(a), lo), (at(b), lo), (at(b), hi), (at(a), hi)], fill=tint("membrane", k), color="ink", width=0.8)
        say(c, (at(a) + at(b)) / 2, (lo + hi) / 2, t)
    # losses: accent lines through the bands and the curve
    for m in (443.1, 372, 359):
        c.segment((at(m), 0.42), (at(m), hi + (0.20 if m == 443.1 else 0.12)), color="accent", width=1.3)
    # marks
    x = at(480)
    ampyx(c, x + 0.02, 2.62, 0.21, width=0.45)
    c.segment((x, hi), (x, 2.49), color="ink", width=0.7)
    say(c, x + 0.02, 3.00, ["the", "queue"])
    x = at(450)
    cone(c, (x - 0.52, 2.72), (x - 0.10, 2.60), 0.13, bands=6, width=0.6)
    lamp_shell(c, x + 0.08, 2.58, 0.22, ribs=7, width=0.5)
    c.segment((x, hi), (x, 2.50), color="ink", width=0.7)
    say(c, x - 0.22, 3.00, ["long shells,", "the hill"])
    say(c, at(443.1) + 0.03, 1.56, ["first great", "loss"], pos="right", color="accent")
    x = at(437.5)
    c.path([(at(439), hi), (at(439), 2.20), (at(436), 2.20), (at(436), hi)], color="ink", width=0.8)
    c.segment((x, 2.20), (x, 2.56), color="ink", width=0.7)
    small_fish(c, x + 0.14, 2.64, 0.95)
    say(c, x + 0.14, 3.00, "first jaws")
    x = at(385.5)
    c.path([(at(388), hi), (at(388), 2.20), (at(383), 2.20), (at(383), hi)], color="ink", width=0.8)
    c.segment((x, 2.20), (x, 2.44), color="ink", width=0.7)
    horn_coral(c, x - 0.06, 2.44, 0.30, width=0.5, arms=False)
    say(c, x, 3.00, "reefs")
    say(c, at(365.5), 2.53, ["two later", "losses"], color="accent")
    # curve
    y = lambda g: 0.42 + g / 3000 * 1.30                                             # noqa: E731
    for g in (0, 1000, 2000, 3000):
        c.segment((at(490), y(g)), (at(355), y(g)), color="muted" if g == 0 else "light", width=0.9 if g == 0 else 0.6)
        say(c, at(490) - 0.05, y(g), {0: "0", 1000: "1,000", 2000: "2,000", 3000: "3,000"}[g], pos="left")
    p = [((float(r["start_ma"]) + float(r["end_ma"])) / 2, int(r["found"])) for r in rows("epochs.csv") if r["group"] == "Metazoa" and float(r["start_ma"]) < 490]
    say(c, 0.03, y(3000) + 0.19, "genera", pos="right")
    q = np.array([(at(a), y(g)) for a, g in p])
    c.path(q, color="membrane", width=1.6)
    for d in q:
        c.circle(d, 0.032, fill="membrane", color="ink", width=0.6, n=24)
    for m in (480, 460, 440, 420, 400, 380, 360):
        c.segment((at(m), 0.42), (at(m), 0.37), color="ink", width=0.7)
        say(c, at(m), 0.27, str(m))
    say(c, (at(490) + at(355)) / 2, 0.09, "million years ago")
