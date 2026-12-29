"""F7, Chapter 3, fig:f7-03-mouse-strains. One black mouse, two branches."""

import numpy as np
from _f7_03 import CODE, inch, lines, say  # noqa: F401
from bhb.figlib import Canvas, bio, figure


def mouse(c, x, y, long=0.62):
    """A black mouse. Its outline is the one of the kit, with the nose at (x, y)."""
    probe = Canvas()
    body = bio.mouse(probe, level=1)
    pts = np.asarray(body.outline, float)
    s = 1.75 * long / (pts[:, 0].max() - pts[:, 0].min())
    pts = (pts - [pts[:, 0].min(), pts[:, 1].min()]) * s + [x, y]
    c.polygon(pts, fill="ink", color="ink", width=0.5)


@figure(
    "f7-03-mouse-strains",
    size=(5.29, 2.75),
    alt=(
        "A time line that ends in 2013. The line C57BL/6 forks in 1951. The upper branch, C57BL/6J, loses a piece of "
        "Nnt: this mouse clears sugar slowly. The lower branch, C57BL/6N, has a change in Crb1: flecks in the retina. "
        "Between the ends: about 220 generations."
    ))
def mouse_strains(c):
    inch(c)
    wide = 2.75

    def at(year):
        return wide * (year - 1948) / 65

    fork, end = at(1951), at(2013)
    c.segment((-0.02, 0), (fork, 0), width=2.0)
    for s, name, gene in ((1, "C57BL/6J", "Nnt"), (-1, "C57BL/6N", "Crb1")):
        y = 0.62 * s
        c.polyline([(fork, 0), (fork + 0.22, y), (end, y)], width=2.0)
        c.text((0.42, y + 0.02), r"\strut\textbf{" + name + "}", pos="above right", gap=1)
        c.point((1.62, y), color="accent", r=3.4)
        c.text((1.62, y - 0.04), r"\strut\textit{" + gene + "}", pos="below", color="accent", gap=2)
        mouse(c, end + 0.12, y - 0.2)
    lines(c, (end + 1.36, 0.62), "clears|sugar slowly", pos="right", align="left", gap=0)
    lines(c, (end + 1.36, -0.62), "flecks in|the retina", pos="right", align="left", gap=0)
    c.arrow((end - 0.06, 0), (end - 0.06, 0.55), color="muted", width=0.9)
    c.arrow((end - 0.06, 0), (end - 0.06, -0.55), color="muted", width=0.9)
    say(c, end + 0.1, 0, "about 220 generations", pos="right", gap=0)
    low = -1.2
    c.segment((0, low), (end, low), width=0.7)
    for year in (1951, 1970, 1990, 2013):
        c.tick((at(year), low), (0, 1))
        c.label((at(year), low), f"{year}", pos="below", gap=3, tick=True)
