"""F5, Chapter 1, fig:f5-01-why-it-stops (06-why-the-cold-stops.md). One ill person among ten others on three days, with
the new cases that one ill person adds in a day beside the share that recovers."""

import numpy as np

from _f5_01 import CODE, ILL, OVER, dot, face, ship, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
DAYS = [("(a)~day 0", 0, "SSSSSSSSSS", "0.76"), ("(b)~day 7", 7, "SRSISRSISR", "0.38"), ("(c)~day 20", 20, "RRSRRRRSRR", "0.13")]


@figure("f5-01-why-it-stops", size=(W, H), aspect="equal",
        alt="Three panels, each with one coughing person in a ring of ten people. Panel a, day 0: all ten are open"
            " circles, not yet ill; bars read new 0.76, well again 0.40. Panel b, day 7: five open, two filled, three"
            " crossed; bars 0.38 and 0.40. Panel c, day 20: two open, eight crossed; bars 0.13 and 0.40.")
def why_it_stops(c):
    c.view(0, W, 0, H)
    rows = ship(20)
    for k, (name, day, people, words) in enumerate(DAYS):
        x, y = 0.88 + 1.77 * k, 1.72
        new = 0.8 * rows[day, 0] / 100
        assert f"{new:.2f}" == words, (day, new)
        c.text((x - 0.8, 2.62), name, pos="right")
        for j, state in enumerate(people):
            q = np.pi / 2 - 2 * np.pi * j / 10
            c.segment((x + 0.24 * np.cos(q), y + 0.24 * np.sin(q)), (x + 0.5 * np.cos(q), y + 0.5 * np.sin(q)), color="muted", width=0.6)
            dot(c, x + 0.6 * np.cos(q), y + 0.6 * np.sin(q), state, r=0.08)
        face(c, x, y, 0.2, "I")
        for y0, word, v, colour, say in ((0.75, "new", new, ILL, words), (0.45, "well again", 0.4, OVER, "0.40")):
            c.text((x - 0.12, y0), "\\strut " + word, pos="left")
            c.polygon([(x - 0.08, y0 - 0.075), (x - 0.08 + 0.72 * v, y0 - 0.075), (x - 0.08 + 0.72 * v, y0 + 0.075), (x - 0.08, y0 + 0.075)], fill=colour,
                      color=None)
            c.text((x - 0.06 + 0.72 * v, y0), say, pos="right")
        c.segment((x - 0.08, 0.32), (x - 0.08, 0.88), color="ink", width=0.8)
    c.text((W / 2, 0.12), "what one ill person adds in a day, and what recovery takes away", color="mutedtext")
