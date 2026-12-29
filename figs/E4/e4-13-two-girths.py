"""E4, Chapter 13, fig:e4-13-two-girths (04-a-giant-weighed-by-two-bones.md). Which bones are measured, and what was published for one skeleton.
Masses in tonnes as listed for the Berlin skeleton: 78.3 (1962), 29.3 (1985), 31.5 (1997), 25.8 (1999), 28.7 (2001); 35.8 with 25 percent from Campione and Evans 2012."""

import numpy as np

from _e4_13 import CODE, bar, bone, lead, oval, person, put, sauropod, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.2
M = 0.158
DATA = [("1962", 78.3), ("1985", 29.3), ("1997", 31.5), ("1999", 25.8), ("2001", 28.7), ("2012", 35.8)]


@figure("e4-13-two-girths", size=(W, H), aspect="equal",
        alt="Left, a sauropod with its upper arm bone and thigh bone marked, and a person. Right, six published masses of the same skeleton from 1962 to 2012, on a scale from 0 to 80 tonnes.")
def girths(c):
    c.view(0, W, 0, H)
    x, y = 0.04, 0.5
    sauropod(c, x, y, M)
    c.segment((0.04, y), (2.85, y), color="muted", width=0.8)
    q = lambda a, b: np.array([x + a * M, y + b * M])  # noqa: E731
    for p, r in (((10.85, 5.15), (10.72, 3.05)), ((6.62, 4.75), (6.98, 2.65))):
        bone(c, q(*p), q(*r), 0.075, "ink", width=0.4, end=1.7)
        m = (q(*p) + q(*r)) / 2
        d = q(*r) - q(*p)
        c.polygon(oval(*m, 0.1, 0.035, turn=np.degrees(np.arctan2(d[1], d[0])) + 90), fill=None, color="accent", width=1.8)
    say(c, 0.62, 2.0, "thigh bone")
    lead(c, (0.75, 1.88), q(6.62, 4.4))
    say(c, 1.96, 1.0, "upper arm bone", pos="right")
    lead(c, (1.95, 0.99), q(10.88, 3.75))
    person(c, 2.62, y, 1.7 * M)
    bar(c, 0.1, 0.27, 5 * M, "5 m")
    # the chart
    at = lambda t: 3.62 + t / 80 * 1.5  # noqa: E731
    say(c, 4.25, 3.05, "one skeleton, six masses")
    for k, (year, t) in enumerate(DATA):
        v = 2.68 - 0.36 * k
        c.segment((at(0), v), (at(80), v), color="muted", width=0.4, dash="dotted")
        say(c, 3.55, v, year, pos="left")
        if year == "2012":
            c.segment((at(26.8), v), (at(44.7), v), color="ink", width=1.4)
            for u in (26.8, 44.7):
                c.segment((at(u), v - 0.05), (at(u), v + 0.05), color="ink", width=1.4)
        c.circle((at(t), v), 0.05, fill="accent" if year == "2012" else "ink", color="ink", width=0.6, n=24)
    c.segment((at(0), 0.62), (at(80), 0.62), color="ink", width=0.9)
    for t in (0, 20, 40, 60, 80):
        c.segment((at(t), 0.62), (at(t), 0.57), color="ink", width=0.9)
        say(c, at(t), 0.46, str(t))
    say(c, at(40), 0.25, "tonnes")
