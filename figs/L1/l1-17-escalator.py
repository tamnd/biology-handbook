"""L1, Chapter 17, fig:l1-17-escalator. Three made-up species on one mountain that gets warmer. Our own drawing."""

from _l1_17 import CODE, peak, tint, w, words
from bhb.figlib import figure

W, H = w(1), 3.5
PW, PH = 2.5, 1.36
X, Y, HALF, HIGH = 1.10, 0.05, 1.02, 1.05
LOW, MID, TOP = tint("series3", 0.45), tint("series1", 0.45), tint("series2", 0.35)

PANELS = 4


@figure("l1-17-escalator", size=(W, H), panels=4, cols=2, aspect="equal",
        alt="Four panels of one mountain with bands for three species A, B and C from low to high. A dashed line for one temperature moves up. The bands of A and B move up, the band of C"
            " shrinks to a small cap, and at the end it is gone.")
def escalator(*cs):
    stages = [("before", (0.06, 0.34), (0.38, 0.66), (0.70, 1.0), 0.70), ("warmer", (0.06, 0.34), (0.38, 0.66), (0.70, 1.0), 0.88),
              ("bands move", (0.20, 0.50), (0.55, 0.84), (0.88, 1.0), 0.88), ("the top is gone", (0.32, 0.64), (0.69, 1.0), None, 1.10)]
    for c, (name, a, b, d, line) in zip(cs, stages, strict=True):
        c.view(0, PW, 0, PH)
        c.caption = name
        bands = [(*a, LOW), (*b, MID)] + ([(*d, TOP)] if d else [])
        peak(c, X, Y, HALF, HIGH, bands)
        for v, letter in zip((a, b, d), "ABC", strict=True):
            if v:
                m = (v[0] + v[1]) / 2
                words(c, X, Y + HIGH * min(m, 0.79 if name == "warmer" else 0.93), letter) if v[1] - v[0] > 0.2 else words(c, X + 0.24, Y + HIGH * 0.97, letter)
        y = Y + HIGH * line
        c.segment((0.06, y), (2.10, y), color="ink", width=0.9, dash="dashed")
        words(c, 2.12, y, "15 °C", pos="right")
        if name == "warmer":
            old = Y + HIGH * 0.70
            c.segment((0.06, old), (2.10, old), color="muted", width=0.7, dash="dotted")
            c.arrow((1.86, old), (1.86, y), color="ink", width=1.4)
