"""E4, Chapter 1, fig:e4-01-summary (summary.md). Order from layers and fossils, years from a crystal, both in one wall."""

from _e4_01 import ASH, CODE, ERA, GREY, KINDS, SHALE, lattice, rect, say, w, zircon  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
WIDE = 1.16


def wall(c, x, y, ash):
    """Three black beds with fossils and grey beds between them; with ash, two pale beds."""
    beds = [("g", 0.12), (1, 0.4), ("g", 0.24), (2, 0.4), ("g", 0.24), (3, 0.4), ("g", 0.12)]
    marks = []
    for k, (what, high) in enumerate(beds):
        c.polygon(rect(x, y, x + WIDE, y + high), fill=GREY[1] if what == "g" else SHALE, color="ink", width=0.6)
        if what != "g":
            for d in (-0.34, 0.0, 0.34):
                KINDS[(0, 2, 3)[what - 1]](c, x + WIDE / 2 + d, y + high / 2, 0.31, fill="white", edge=None, width=0)
        elif ash and high > 0.2:
            c.polygon(rect(x, y + 0.075, x + WIDE, y + 0.165), fill=ASH, color="ink", width=0.5)
            marks.append(y + 0.12)
        y += high
    return marks


@figure("e4-01-summary", size=(W, H), aspect="equal",
        alt="Left a wall with three fossils, right a crystal with filled and hollow circles, in the middle the wall with two dated ash beds, and below the strip of ten metres with four marks.")
def summary(c):
    c.view(0, W, 0, H)
    y0 = 1.32
    xl, xm = 0.02, 2.06
    wall(c, xl, y0, False)
    marks = wall(c, xm, y0, True)
    say(c, xl + WIDE / 2, y0 + 2.07, "order")
    say(c, xm + WIDE / 2, y0 + 2.07, "dates")
    # the crystal, upright
    xr, yr = 4.72, y0 + 0.96
    p = sh.place(zircon(1.75, 0.98, 0.2), (xr, yr), 90, 1.0, False)
    c.polygon(p, fill=tint("water", 0.86), color="ink", width=1.0)
    order = list(sh.rng("e4-01-summary", 11).permutation(48))
    lattice(c, xr, yr, 0.8, 1.06, set(order[:20]), cols=6, rows=8, r=0.045)
    say(c, xr, y0 + 2.07, "years")
    c.arrow((xl + WIDE + 0.1, yr), (xm - 0.1, yr), color="ink", width=1.6)
    for m, t in zip(marks, ("445.7", "438.7"), strict=True):
        say(c, xm + WIDE + 0.08, m, t, pos="right")
    c.arrow((xr - 0.6, yr), (xm + WIDE + 0.12, yr), color="ink", width=1.6)
    # the strip
    a, b, y, tall = 0.06, W - 0.06, 0.42, 0.26
    at = lambda t: b - (b - a) * t / 4540                                       # noqa: E731
    for e, s, t in (("old", 4540, 538.8), ("paleozoic", 538.8, 251.9), ("mesozoic", 251.9, 66.0), ("cenozoic", 66.0, 0)):
        c.polygon(rect(at(s), y, at(t), y + tall), fill=ERA[e], color=None, width=0)
    c.polygon(rect(a, y, b, y + tall), fill=None, color="ink", width=0.9)
    for t in (4540, 4374, 538.8, 66.0):
        c.segment((at(t), y - 0.06), (at(t), y + tall + 0.06), color="accent", width=1.6)
    say(c, a - 0.03, y + tall + 0.17, "the Earth forms", pos="right")
    say(c, at(4374) - 0.03, y - 0.17, "oldest crystals", pos="right")
    say(c, at(538.8) + 0.08, y + tall + 0.17, "Cambrian", pos="left")
    say(c, b + 0.03, y - 0.17, "Cenozoic", pos="left")
    say(c, W / 2, y + tall / 2, "ten metres of paper")
