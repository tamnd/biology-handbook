"""E4, Chapter 1, fig:e4-01-ten-metre-strip (07-ten-metres-of-paper.md). Ten metres stand for 4,540 million years."""

from _e4_01 import CODE, ERA, lead, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1
MY = 454.0                      # million years for one metre
X0, X1 = 0.06, W - 0.06
TALL = 0.3


@figure("e4-01-ten-metre-strip", size=(W, H), aspect="equal",
        alt="A strip of 10 metres with the oldest crystals at 0.37 and the Cambrian at 8.81 metres, its last 1.19 metres in three tints, and its last 14.5 centimetres with a thin dark line for our species.")
def strip(c):
    c.view(0, W, 0, H)
    ys = (2.42, 1.4, 0.4)
    spans = (10.0, 538.8 / MY, 66.0 / MY)                                    # metres shown
    eras = [("old", 4540, 538.8), ("paleozoic", 538.8, 251.9), ("mesozoic", 251.9, 66.0), ("cenozoic", 66.0, 0)]
    for y, m in zip(ys, spans, strict=True):
        at = lambda t, m=m: X1 - (X1 - X0) * (t / MY) / m                    # noqa: E731
        for name, a, b in eras:
            a = min(a, m * MY)
            if a > b:
                c.polygon(rect(at(a), y, at(b), y + TALL), fill=ERA[name], color=None, width=0)
        c.polygon(rect(X0, y, X1, y + TALL), fill=None, color="ink", width=0.9)
    whole = lambda t: X1 - (X1 - X0) * (t / MY) / 10                          # noqa: E731
    for m in range(1, 10):
        x = X0 + (X1 - X0) * m / 10
        c.segment((x, ys[0]), (x, ys[0] + 0.07), color="ink", width=0.5)
    # the first strip
    x = whole(4374)
    c.segment((x, ys[0]), (x, ys[0] + TALL + 0.07), color="accent", width=1.6)
    say(c, X0 - 0.02, ys[0] + TALL + 0.17, "oldest crystals, 0.37 m", pos="right")
    x = whole(538.8)
    c.segment((x, ys[0]), (x, ys[0] + TALL + 0.07), color="accent", width=1.6)
    say(c, X1 + 0.02, ys[0] + TALL + 0.17, "Cambrian begins, 8.81 m", pos="left")
    say(c, (X0 + whole(538.8)) / 2, ys[0] + TALL / 2 + 0.03, "10 metres")
    # the zoom lines
    for a, y, below, m in ((538.8, ys[0], ys[1], 10.0), (66.0, ys[1], ys[2], spans[1])):
        x = X1 - (X1 - X0) * (a / MY) / m
        lead(c, (x, y), (X0, below + TALL), color="muted", dash="dashed")
        lead(c, (X1, y), (X1, below + TALL), color="muted", dash="dashed")
    late = lambda t: X1 - (X1 - X0) * t / 538.8                               # noqa: E731
    for name, a, b in (("Paleozoic", 538.8, 251.9), ("Mesozoic", 251.9, 66.0), ("Cenozoic", 66.0, 0)):
        say(c, (late(a) + late(b)) / 2, ys[1] + TALL / 2, name)
    say(c, X0 - 0.02, ys[1] - 0.14, "the last 1.19 m", pos="right")
    say(c, X0 - 0.02, ys[2] - 0.14, "the last 14.5 cm", pos="right")
    x = X1 - (X1 - X0) * 0.315 / 66.0
    c.polygon(rect(x, ys[2], X1, ys[2] + TALL), fill="ink", color=None, width=0)
    lead(c, (x + 0.01, ys[2] - 0.02), (x + 0.01, ys[2] - 0.08))
    say(c, X1 + 0.02, ys[2] - 0.17, "our species, 0.7 mm", pos="left")
