"""C1, Chapter 2, fig:neurohr. Yeast cells that are held from dividing swell, but not all of their parts keep up
(neurohr2019). Left, the cells over six hours; right, how much each part grows by hour six."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib import bio
from bhb.figlib import physics as ph

from _c1_02 import CODE, LIVING, STORE  # noqa: F401

HOURS = [0, 3, 6]
WIDTH = [5.0, 7.6, 10.5]        # ball width of a held cell, micrometres (volume 65 to 600 um^3)
PARTS = [("cell minus", "vacuole", 7.9), ("all", "protein", 5.5),
         ("dissolved", "protein", 3.6), ("RNA", "", 3.6)]


def yeast_ball(c, centre, r, big):
    """A yeast cell: a round cell with a bud scar; the big ones show a wide vacuole."""
    c.circle(centre, r, fill=tint(LIVING, 0.62), color="ink", width=0.8)
    if big:
        c.circle((centre[0] + 0.2 * r, centre[1]), 0.6 * r, fill=tint(STORE, 0.86), color="muted", width=0.5)
    c.path([(centre[0] - r, centre[1] - 0.3 * r), (centre[0] - r + 0.5, centre[1] - 0.3 * r)],
           color="ink", width=1.2)


@figure("c1-02-neurohr", size=(FULL, 3.2), aspect="equal",
        alt="On the left, two rows of yeast cells over six hours at 37 degrees. In the upper row the cells swell "
            "to nine times the volume, in the lower row they stay small. On the right, a bar chart of growth "
            "from hour 1 to hour 6: volume without the vacuole 7.9 times, all protein 5.5 times, dissolved "
            "protein and RNA 3.6 times.")
def neurohr(c):
    assert round((WIDTH[2] / WIDTH[0]) ** 3) == 9
    cols = [6, 22, 40]
    for x, w in zip(cols, WIDTH):
        yeast_ball(c, (x, 24), w / 2, big=w > 6)        # upper row: held from dividing, swells
        yeast_ball(c, (x, 6), WIDTH[0] / 2, big=False)  # lower row: keeps dividing, stays small
    for x, h in zip(cols, HOURS):
        c.text((x, -4), f"{h} h", pos="center", size="footnotesize")
    c.text((cols[-1] + 9, 24), "held", pos="right", color="muted", size="footnotesize")
    c.text((cols[-1] + 9, 6), "dividing", pos="right", color="muted", size="footnotesize")
    c.text((6, 32), r"37\,^{\circ}\mathrm{C}", pos="center", math=True, size="footnotesize")
    bio.scale_bar(c, (0, -9), 5)
    # right: how much each part grows by hour six
    base = (66, -6)
    scale, w, gap = 2.2, 4.0, 3.0
    values = [p[2] for p in PARTS]
    ph.energy_bars(c, base, values, colors=["series1", "series2", "series3", "series4"],
                   scale=scale, w=w, gap=gap, total=7.9)
    for i, (a, b, v) in enumerate(PARTS):
        x = base[0] + i * (w + gap) + w / 2
        c.label((x, base[1] + scale * v), f"{v}", pos="above", size="footnotesize", tick=True)
        c.text((x, base[1] - 3), a, pos="center", size="scriptsize")
        if b:
            c.text((x, base[1] - 6), b, pos="center", size="scriptsize")
    c.text((base[0] - 6, base[1] + scale * 9), r"growth (times)", pos="above right", color="muted",
           size="footnotesize")
