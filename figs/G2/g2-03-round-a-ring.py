"""G2, Chapter 3, fig:g2-03-round-a-ring. Four steps that turn a single-stranded ring of DNA into a closed double ring."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, RNA, arcs, end, inch, lead, lines, pol, say, tint, tipped  # noqa: F401
from bhb.figlib import figure

PANELS = 4  # the steps of mech:g2-03-round-a-ring

R, r = 0.47, 0.37
X = (0.58, 1.92, 3.26, 4.6)
TOP = 70.0


def rung(c, x, a, b):
    for t in np.arange(a, b, 15):
        u = np.array([np.cos(np.radians(t)), np.sin(np.radians(t))])
        c.segment((x + R * u[0], R * u[1]), (x + r * u[0], r * u[1]), color="muted", width=0.6)


@figure(
    "g2-03-round-a-ring",
    size=(5.3, 1.75),
    alt=(
        "Four rings side by side. 1: a single strand of DNA with a short piece of RNA paired to it. 2: a new strand of "
        "DNA has grown from the RNA most of the way round, with a polymerase at its end. 3: the RNA has been replaced by "
        "DNA and one gap in the backbone is left. 4: ligase has closed the gap, and the ring has two whole strands."
    ))
def round_a_ring(c):
    inch(c)
    words = ("RNA primer", "DNA grows", "RNA replaced", "nick closed")
    for k, x in enumerate(X):
        c.circle((x, 0), R, color=OLD, width=2.6)
        if k in (0, 1):
            rung(c, x, TOP + 6, TOP + 45)
            c.path(arcs(x, 0, r, TOP, TOP + 45), color=RNA, width=3.2)
        if k == 1:
            rung(c, x, TOP + 50, TOP + 262)
            q = arcs(x, 0, r, TOP + 45, TOP + 262)
            pol(c, x + 0.42 * np.cos(np.radians(TOP + 262)), 0.42 * np.sin(np.radians(TOP + 262)), 0.16, 0.16)
            tipped(c, q, width=2.6)
        if k >= 2:
            rung(c, x, 0, 360)
        if k == 2:
            tipped(c, arcs(x, 0, r, TOP + 47, TOP + 400), width=2.6)
            lead(c, (x + 0.27 * np.cos(np.radians(TOP + 43.5)), 0.27 * np.sin(np.radians(TOP + 43.5))), (x, 0.08))
            say(c, x, -0.03, "nick")
        if k == 3:
            c.circle((x, 0), r, color=NEW, width=2.6)
        c.circle((x - 0.5, 0.72), 0.095, color="ink", width=0.8)
        c.text((x - 0.5, 0.72), str(k + 1))
        say(c, x - 0.36, 0.72, words[k], pos="right", gap=0)
        if k < 3:
            c.arrow((x + 0.58, 0), (x + 0.76, 0), color="muted", width=1.2)
    for k, name in enumerate(("RNA polymerase", "DNA polymerase", "Pol I", "ligase")):
        say(c, X[k], -0.68, name, color="muted")
