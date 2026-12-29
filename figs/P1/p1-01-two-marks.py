"""P1, Chapter 1, fig:p1-01-two-marks (section 5). Heavy oxygen in the water or in the carbonate (ruben1941, after kimballphotosynthesis)."""

from _p1_01 import ball, gas, h2o, head, o2, say, sh, sun, w
from bhb.figlib import figure, tint

PANELS = 2
W, H = w(1), 3.1
ALGA = tint("plastid", 0.45)


def carbonate(c, x, y, r, marked=False):
    """One carbon with three oxygen atoms."""
    for dx, dy in ((-1.6, -0.75), (1.6, -0.75), (0, 1.55)):
        ball(c, x + dx * r, y + dy * r, r, "O", marked)
    ball(c, x, y, r, "C")


def flask(c, water, carb, out, wet, salt):
    c.view(-1.28, 1.28, 0, 2.62)
    glass = [(-0.20, 1.78), (-0.20, 1.52), (-0.98, 0.42), (-0.98, 0.14), (-0.84, 0.05), (0.84, 0.05), (0.98, 0.14), (0.98, 0.42), (0.20, 1.52), (0.20, 1.78)]
    c.polygon([(-0.62, 0.92), (-0.965, 0.42), (-0.965, 0.14), (-0.83, 0.065), (0.83, 0.065), (0.965, 0.14), (0.965, 0.42), (0.62, 0.92)], fill=tint("plastid", 0.86), color=None)
    rs = sh.rng("p1-01", "algae")
    for x, y in ((-0.88, 0.32), (-0.84, 0.14), (-0.60, 0.80), (-0.30, 0.85), (0.02, 0.84), (0.36, 0.86), (0.60, 0.79), (0.89, 0.24), (0.76, 0.13), (-0.45, 0.12), (0.0, 0.12), (0.45, 0.12), (-0.84, 0.50)):
        c.circle((x + rs.uniform(-0.02, 0.02), y), 0.035, fill=ALGA, color="plastid", width=0.5)
    c.path(glass, color="ink", width=1.4)
    c.segment((-0.62, 0.92), (0.62, 0.92), color="water", width=0.9)
    h2o(c, -0.64, 0.645, 0.062, wet)
    say(c, -0.49, 0.62, "water", pos="right")
    say(c, 0.84, 0.62, water, pos="left")
    carbonate(c, -0.64, 0.33, 0.052, salt)
    say(c, -0.49, 0.33, "carbonate", pos="right")
    say(c, 0.90, 0.33, carb, pos="left")
    gas(c, (0.0, 1.02), (0.0, 1.98), color="ink")
    o2(c, -0.62, 2.22, 0.075, wet)
    say(c, -0.44, 2.22, "oxygen gas", pos="right")
    head(c, 0.80, 2.22, out)
    sun(c, -1.02, 1.56, 0.11)


@figure("p1-01-two-marks", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Two panels, each with a flask of green algae in light. a: the water is marked, with 0.85 percent heavy oxygen, the carbonate is ordinary at the start with "
            "0.20, and the oxygen gas has 0.86. b: the water is ordinary with 0.20, the carbonate is marked with 0.57 to 0.68, and the oxygen gas has 0.20.")
def marks(a, b):
    flask(a, "0.85", "0.20", "0.86", True, False)
    a.caption = "the water is marked"
    flask(b, "0.20", "0.57 to 0.68", "0.20", False, True)
    b.caption = "the carbonate is marked"
