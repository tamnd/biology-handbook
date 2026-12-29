"""M2, Chapter 15, fig:m2-15-one-glucose. The roads of one glucose molecule."""

import numpy as np
from _m2_15 import disc, inch, lines
from bhb.figlib import figure, tint

AIR = 4.72


def chain(c, x, y, row, full=(), step=0.21):
    c.segment((x, y), (x + step * (len(row) - 1), y), width=1.1, layer=2)
    for k, n in enumerate(row):
        disc(c, (x + step * k, y), n, n in full)


def out(c, x, y, nums, words=""):
    """Full discs on their way into the breath."""
    for k, n in enumerate(nums):
        disc(c, (x + 0.21 * k, y), n, True)
    c.arrow((x + 0.21 * len(nums) - 0.07, y), (AIR - 0.02, y), color="accent", width=1.6)
    if words:
        c.text((x - 0.13, y), words, pos="left")


@figure(
    "m2-15-one-glucose",
    size=(5.35, 3.6),
    alt=(
        "In the middle at the top a chain of six carbon atoms with the numbers 1 to 6. A thin arrow leads left to glycogen, marked"
        " back within a night. A thick arrow leads down to two pyruvates; carbons 3 and 4 leave as carbon dioxide on the way to"
        " acetyl-CoA. In the ring carbons 2 and 5 leave in the second turn, and carbons 1 and 6 from the third turn on. Side arrows"
        " lead from pyruvate to lactate and back to glucose, and to amino acids and protein. From acetyl-CoA one leads to fat,"
        " marked months. From the top one leads right to ribose, where carbon 1 leaves."
    ))
def fates(c):
    inch(c)
    m = 2.35
    top, pyr, ace, ring = 3.2, 2.3, 1.45, 0.46
    chain(c, m - 0.525, top, (1, 2, 3, 4, 5, 6))
    c.text((m, top + 0.22), "glucose")
    c.rounded_rect(AIR, 0.0, AIR + 0.55, top + 0.12, 0.08, fill=tint("water", 0.8), color="water", width=1.0)
    lines(c, (AIR + 0.275, 1.75), "breath")
    c.label((AIR + 0.275, 1.5), r"\mathrm{CO_{2}}", pos="center")
    # down the main road
    c.arrow((m, top - 0.15), (m, pyr + 0.36), width=3.2)
    chain(c, m - 0.72, pyr, (1, 2, 3), (3,))
    chain(c, m + 0.3, pyr, (4, 5, 6), (4,))
    c.text((m, pyr + 0.23), "two pyruvates")
    c.arrow((m, pyr - 0.18), (m, ace + 0.36), width=3.2)
    out(c, m + 0.95, (pyr + ace) / 2, (3, 4))
    c.path([(m + 0.05, (pyr + ace) / 2), (m + 0.82, (pyr + ace) / 2)], color="accent", width=1.0)
    chain(c, m - 0.55, ace, (1, 2))
    chain(c, m + 0.34, ace, (5, 6))
    c.text((m, ace + 0.23), "acetyl-CoA")
    c.arrow((m, ace - 0.18), (m, ring + 0.48), width=3.2)
    for a in (80, 200, 320):
        t = np.radians(np.linspace(a, a - 100, 24))
        c.path(np.stack([m + 0.38 * np.cos(t), ring + 0.38 * np.sin(t)], axis=1), width=1.7, arrow="->")
    lines(c, (m, ring), "citric|acid cycle")
    out(c, 4.12, ring + 0.3, (2, 5), "second turn")
    out(c, 4.12, ring - 0.2, (1, 6), "from the third")
    # ribose
    c.arrow((m + 0.68, top), (3.45, top), width=1.0)
    c.text((3.72, top), "ribose")
    c.arrow((4.0, top), (4.2, top), color="accent", width=1.0)
    out(c, 4.32, top, (1,))
    # the side roads
    c.arrow((m - 0.68, top), (1.05, top), width=1.0)
    c.text((0.66, top), "glycogen")
    lines(c, (0.66, top - 0.27), "back within a night", color="mutedtext")
    c.arrow((m - 0.86, pyr + 0.05), (0.98, pyr + 0.12), width=1.0)
    c.text((0.66, pyr + 0.15), "lactate")
    c.path([(0.95, pyr + 0.27), (m - 0.6, top - 0.14)], width=1.0, arrow="->", dash="densely dashed")
    c.arrow((m - 0.86, pyr - 0.07), (1.12, pyr - 0.42), width=1.0)
    lines(c, (0.66, pyr - 0.5), "amino acids,|protein")
    c.arrow((m - 0.69, ace - 0.03), (0.92, ace - 0.33), width=1.0)
    c.text((0.66, ace - 0.38), "fat")
    c.text((0.66, ace - 0.62), "months", color="mutedtext")
