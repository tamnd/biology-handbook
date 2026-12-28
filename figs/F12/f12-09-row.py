"""F12, Chapter 9, fig:f12-09-row (section 1). Four dogs and a wolf of today at one scale, with their common ancestor above."""

from _f12_09 import GREY, MID, RED, dog, head, put, say, tip_top, w
from bhb.figlib import figure

W, H = w(1), 2.92
CM = 0.83 / 90       # inches on the page for one centimetre
GROUND = 0.46
ROW = [("wolf", 75, 0.85, "grey wolf"), ("dane", 85, 2.15, "Great Dane"), ("collie", 53, 3.23, "sheep dog"), ("village", 50, 4.14, "village dog"), ("pom", 21, 4.93, "Pomeranian")]
FORK, OLD = 1.90, 2.24


@figure("f12-09-row", size=(W, H), aspect="equal",
        alt="Five animals from the side on one ground line, with a scale at the left from 0 to 90 centimetres. From left to right: a grey wolf with its shoulder at 75 "
            "centimetres, a Great Dane at 85, a sheep dog at 53, a village dog at 50 and a Pomeranian at 21. Lines go up from the four dogs and join. The joined line and "
            "a line from the wolf meet at the top at old wolves.")
def row(c):
    c.view(0, W, 0, H)
    for v in (0, 30, 60, 90):
        y = GROUND + v * CM
        c.segment((0.36, y), (W - 0.02, y), color="light" if v else "ink", width=0.6 if v else 1.0)
        say(c, 0.30, y, str(v), pos="left")
    say(c, 0.30, GROUND + 108 * CM, "cm", pos="left")
    for kind, tall, x, name in ROW:
        s = tall * CM
        low = GROUND + s * tip_top(kind) + 0.05
        c.segment((x + 0.1 * s, low), (x + 0.1 * s, OLD if kind == "wolf" else FORK), color="ink", width=1.0)
        dog(c, put(x, GROUND, s), kind, fill=MID if kind == "wolf" else RED if kind == "pom" else GREY, k=max(0.65, s))
        say(c, x, GROUND - 0.15, name)
        say(c, x, GROUND - 0.33, f"{tall} cm")
    ends = [x + 0.1 * t * CM for k, t, x, _ in ROW]
    mid = (ends[1] + ends[-1]) / 2
    c.segment((ends[1], FORK), (ends[-1], FORK), color="ink", width=1.0)
    c.segment((mid, FORK), (mid, OLD), color="ink", width=1.0)
    c.segment((ends[0], OLD), (mid, OLD), color="ink", width=1.0)
    top = (ends[0] + mid) / 2
    c.segment((top, OLD), (top, OLD + 0.20), color="ink", width=1.0)
    head(c, top, OLD + 0.33, "old wolves")
