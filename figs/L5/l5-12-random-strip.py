"""L5, Chapter 12, fig:l5-12-random-strip (01-where-do-you-throw-the-square.md). The four steps that place one square by
chance. The two numbers are an example."""

from _l5_12 import CODE, GREEN, die, frame, rosette, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:l5-12-place-a-square


def field(p):
    p.polygon([(0.12, 0.12), (1.12, 0.12), (1.12, 1.02), (0.12, 1.02)], fill=tint(GREEN, 0.8), color="muted", width=0.6)


def tapes(p):
    p.segment((0.12, 0.12), (1.12, 0.12), color="ink", width=1.6)
    p.segment((0.12, 0.12), (0.12, 1.02), color="ink", width=1.6)
    for k in range(11):
        p.segment((0.12 + 0.1 * k, 0.12), (0.12 + 0.1 * k, 0.07), color="ink", width=0.6)
    for k in range(10):
        p.segment((0.12, 0.12 + 0.1 * k), (0.07, 0.12 + 0.1 * k), color="ink", width=0.6)


@figure("l5-12-random-strip", size=(w(1), 1.85), panels=4, aspect="equal",
        alt="Four panels in a row. Panel a: tapes along the lower and the left edge of a field. Panel b: two pairs of"
            " dice, and under them 7 and 4. Panel c: dashed lines lead from the 7 on the lower tape and the 4 on the left"
            " tape to one point. Panel d: a square lies with its upper right corner on that point, with two plants inside.")
def random_strip(p1, p2, p3, p4):
    for p in (p1, p2, p3, p4):
        p.view(-0.1, 1.2, -0.16, 1.1)
    field(p1)
    tapes(p1)
    p1.caption = "two tapes"
    die(p2, 0.2, 0.78, 0.24, 2)
    die(p2, 0.48, 0.78, 0.24, 1)
    die(p2, 0.78, 0.78, 0.24, 1)
    die(p2, 1.06, 0.78, 0.24, 4)
    p2.text((0.34, 0.38), "\\strut 7", color="accent")
    p2.text((0.92, 0.38), "\\strut 4", color="accent")
    p2.caption = "two numbers"
    field(p3)
    tapes(p3)
    x, y = 0.82, 0.52
    p3.segment((x, 0.12), (x, y), color="accent", width=1.0, dash="dashed")
    p3.segment((0.12, y), (x, y), color="accent", width=1.0, dash="dashed")
    p3.circle((x, y), 0.035, color=None, fill="accent", n=14)
    p3.text((x, -0.04), "\\strut 7", color="accent")
    p3.text((-0.02, y), "\\strut 4", color="accent")
    p3.caption = "walk there"
    field(p4)
    tapes(p4)
    rosette(p4, x - 0.17, y - 0.09, 0.06)
    rosette(p4, x - 0.08, y - 0.17, 0.06, turn=20)
    rosette(p4, 0.32, 0.3, 0.065, turn=10)
    rosette(p4, 0.36, 0.82, 0.065)
    rosette(p4, 0.98, 0.8, 0.065, turn=25)
    frame(p4, x - 0.25, y - 0.25, 0.25, width=1.6)
    p4.circle((x, y), 0.035, color=None, fill="accent", n=14)
    p4.caption = "lay and count"
