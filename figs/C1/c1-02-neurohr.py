"""C1, Chapter 2, fig:neurohr. Yeast cells that are held from dividing swell, but not all of their parts keep up
(neurohr2019). Left, the cells over six hours; right, how much each part grows by hour six."""

import numpy as np

from _c1_kit import Part, inches, lines
from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio
from bhb.figlib import physics as ph

from _c1_02 import CODE, LIVING, STORE  # noqa: F401

HOURS = [0, 3, 6]
WIDTH = [5.0, 7.6, 10.5]        # ball width of a held cell, micrometres (volume 65 to 600 um^3)
PARTS = [("cell, no\\\\vacuole", 7.9), ("all\\\\protein", 5.5), ("dissolved\\\\protein", 3.6), ("RNA", 3.6)]


def yeast_ball(c, centre, r, big):
    """A yeast cell: a round cell with a bud scar; the big ones show a wide vacuole."""
    c.circle(centre, r, fill=tint(LIVING, 0.62), color="ink", width=0.8)
    if big:
        c.circle((centre[0] + 0.2 * r, centre[1]), 0.6 * r, fill=tint(STORE, 0.86), color="muted", width=0.5)
    a = np.radians([190, 197, 204])
    c.path([(centre[0] + 0.86 * r * np.cos(t), centre[1] + 0.86 * r * np.sin(t)) for t in a], color="ink", width=1.2)


@figure("c1-02-neurohr", size=(FULL, 2.5), aspect="equal",
        alt="On the left, two rows of yeast cells over six hours at 37 degrees. In the upper row the cells swell "
            "to nine times the volume, in the lower row they stay small. On the right, a bar chart of growth "
            "from hour 1 to hour 6: volume without the vacuole 7.9 times, all protein 5.5 times, dissolved "
            "protein and RNA 3.6 times.")
def neurohr(c):
    assert round((WIDTH[2] / WIDTH[0]) ** 3) == 9
    inches(c, FULL, 2.5)
    cells = Part(c, (0, 0), 0.05)                       # 0.05 in for one micrometre
    cols = [0.28, 0.9, 1.62]
    up, low = 1.72, 0.92
    for x, w in zip(cols, WIDTH):
        yeast_ball(cells, (x / 0.05, up / 0.05), w / 2, big=w > 6)          # upper row: held from dividing, swells
        yeast_ball(cells, (x / 0.05, low / 0.05), WIDTH[0] / 2, big=False)  # lower row: keeps dividing, stays small
    for x, h in zip(cols, HOURS):
        c.text((x, 0.52), f"{h} h", pos="center")
    c.text((1.95, up), "held", pos="right", color="mutedtext")
    c.text((1.95, low), "dividing", pos="right", color="mutedtext")
    c.label((0.05, 2.25), r"37\,^{\circ}\mathrm{C}", pos="right", gap=0)
    bio.scale_bar(cells, (0.13 / 0.05, 0.28 / 0.05), 5)
    # right: how much each part grows by hour six
    x0, y0, k = 2.95, 0.5, 0.19
    c.text((x0 - 0.05, 2.25), "growth (times)", pos="right", color="mutedtext")
    c.path([(x0, y0), (5.15, y0)], color="ink", width=0.9)
    for i, (words, v) in enumerate(PARTS):
        x = x0 + 0.27 + 0.54 * i
        c.polygon([(x - 0.15, y0), (x + 0.15, y0), (x + 0.15, y0 + k * v), (x - 0.15, y0 + k * v)], color="ink",
                  width=0.7, fill=tint(f"series{i + 1}", 0.35))
        c.label((x, y0 + k * v), f"{v}", pos="above", size="footnotesize", tick=True)
        lines(c, (x, y0 - 0.02), words, pos="below", size="footnotesize")
