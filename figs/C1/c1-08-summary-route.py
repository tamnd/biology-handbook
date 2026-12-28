"""C1, Chapter 8, fig:summary-route. A clean redraw of the whole export route on one line, with the five homed terms
marked where they act: the endoplasmic reticulum, the Golgi apparatus, the secretory pathway (the whole road), the
secretory granule, and exocytosis (the last step). A thin branch forks to the lysosome. The clocks from the chapter
are repeated. A drawing of our own, not to scale.

The times are those of boyer2023 (about 30 min to the Golgi, 2 h to the granule, 3 h to the cut) and the sizes of
verissimo2013 and asai2022 (vesicle 60 to 80 nm, granule 250 nm)."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_08 import (BLOOD, CYTO, ER, FLOW, GOLGI, GRAIN, MEMBRANE, TAG, cargo_dot, flow_arrow, golgi, grain, lead, ribosomes, sac,
    tag_flag, vesicle)


CODE = "C1"

T_GOLGI, T_GRANULE, T_CUT = 30, 2, 3        # minutes, hours, hours (boyer2023)
VESICLE_LOW, VESICLE_HIGH, GRANULE_NM = 60, 80, 250      # nm (verissimo2013, asai2022)


@figure("c1-08-summary-route", size=(5.0, 2.75), alt="One road across a cell with five marks: the endoplasmic reticulum, the Golgi apparatus, a storage "
            "grain, and the cell membrane where a grain empties into the blood. A side branch leaves the Golgi "
            "apparatus towards a lysosome, marked with a tag. Above the road, the times: fold and check, 30 minutes "
            "to the Golgi, 2 hours to a grain, 3 hours to cut.")
def summary_route(c):
    inches(c, 5.0, 2.75)
    right, lo, hi, y = 4.1, 0.05, 2.3, 1.45
    c.polygon([(0, lo), (right, lo), (right, hi), (0, hi)], fill=CYTO, color=None)
    for a, b in ((lo, y - 0.12), (y + 0.12, hi)):
        c.segment((right, a), (right, b), color=MEMBRANE, width=1.7)
    c.polygon([(4.32, lo), (4.66, lo), (4.66, hi), (4.32, hi)], fill=tint(BLOOD, 0.75), color=None)
    for x in (4.32, 4.66):
        c.segment((x, lo), (x, hi), color=BLOOD, width=1.0)
    # The stations: sheet, bag, stack, grain, open grain.
    for k in range(3):
        x = np.linspace(0.1, 0.92, 30)
        line = np.stack([x, y - 0.2 + 0.2 * k + 0.02 * np.sin(9 * x + k)], axis=1)
        sac(c, line, 0.06)
        ribosomes(c, line, 0.03 + 0.02, r=0.02, step=0.11)
    c.arrow((1.0, y), (1.14, y), color=FLOW, width=1.2)
    vesicle(c, (1.27, y), 0.09)
    c.arrow((1.4, y), (1.56, y), color=FLOW, width=1.2)
    golgi(c, (1.82, y), 0.72, 0.42, n=5, angle=-90, bow=0.08)
    c.arrow((2.07, y), (2.5, y), color=FLOW, width=1.2)
    grain(c, (2.8, y), 0.2)
    c.arrow((3.08, y), (3.62, y), color=FLOW, width=1.2)
    a = np.radians(np.linspace(40, 320, 50))
    bag = np.vstack([[(right, y + 0.12)], np.stack([right - 0.2 + 0.19 * np.cos(a), y + 0.19 * np.sin(a)], axis=1), [(right, y - 0.12)]])
    c.polygon(bag, fill="white", color=None)
    c.polyline(bag, color=MEMBRANE, width=1.7)
    for q in ((-0.26, 0.05), (-0.2, -0.06), (-0.1, 0.03), (0.08, 0.05), (0.12, -0.05), (0.32, 0.1), (0.4, -0.03), (0.3, -0.15)):
        cargo_dot(c, (right + q[0], y + q[1]), 0.03)
    # The side branch to the lysosome.
    flow_arrow(c, [(2.05, y - 0.22), (2.22, y - 0.52), (2.5, y - 0.72)], width=1.2, color=TAG)
    tag_flag(c, (2.2, y - 0.5), (2.32, y - 0.24))
    c.circle((2.76, y - 0.8), 0.19, fill=tint(GRAIN, 0.35), color=GRAIN, width=1.0)
    for q in ((-0.08, 0.05), (0.06, 0.07), (0.01, -0.06)):
        cargo_dot(c, (2.76 + q[0], y - 0.8 + q[1]), 0.028)
    c.text((2.98, y - 0.8), "lysosome", pos="right", gap=0.5)
    # The names, and the times above the road.
    lines(c, (0.5, y - 0.55), r"endoplasmic\\reticulum", color=ER)
    lines(c, (1.62, y - 0.68), r"Golgi\\apparatus", color=GOLGI)
    c.text((2.8, y + 0.32), "secretory granule", pos="center")
    c.text((3.68, 0.2), "exocytosis", pos="center")
    lead(c, (3.76, 0.3), (3.86, y - 0.24))
    lines(c, (0.5, 2.05), r"fold and check", color="muted")
    for x, words in ((1.82, "30 min"), (2.8, "2 h"), (3.5, r"3 h: cut")):
        c.text((x, 2.05), words, pos="center", color="muted")
    c.text((2.05, 2.46), "the secretory pathway", pos="center")
    c.arrow((3.0, 2.46), (3.9, 2.46), color=FLOW, width=1.0)
    c.text((4.49, 2.46), "blood", pos="center", color=BLOOD)
