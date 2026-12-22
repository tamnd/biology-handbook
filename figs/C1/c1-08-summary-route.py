"""C1, Chapter 8, fig:summary-route. A clean redraw of the whole export route on one line, with the five homed terms
marked where they act: the endoplasmic reticulum, the Golgi apparatus, the secretory pathway (the whole road), the
secretory granule, and exocytosis (the last step). A thin branch forks to the lysosome. The clocks from the chapter
are repeated. A drawing of our own, not to scale.

The times are those of boyer2023 (about 30 min to the Golgi, 2 h to the granule, 3 h to the cut) and the sizes of
verissimo2013 and asai2022 (vesicle 60 to 80 nm, granule 250 nm)."""

import numpy as np

from bhb.figlib import WIDE, figure, tint

from _c1_08 import (BLOOD, CYTO, ER, FLOW, GOLGI, MEMBRANE, TAG, clock, er_patch, flow_arrow, golgi_patch, grain,
                    tag_flag, vesicle)

CODE = "C1"

T_GOLGI, T_GRANULE, T_CUT = 30, 2, 3        # minutes, hours, hours (boyer2023)
VESICLE_LOW, VESICLE_HIGH, GRANULE_NM = 60, 80, 250      # nm (verissimo2013, asai2022)


@figure("c1-08-summary-route", size=(WIDE, 2.6), aspect="auto",
        alt="One road across a cell with five marks: the endoplasmic reticulum, the Golgi apparatus, a storage "
            "grain, and the cell membrane where a grain empties into the blood. A side branch leaves the Golgi "
            "apparatus towards a lysosome, marked with a tag. Above the road, the times: fold and check, 30 minutes "
            "to the Golgi, 2 hours to a grain, 3 hours to cut.")
def summary_route(c):
    assert T_GOLGI == 30 and T_GRANULE == 2 and T_CUT == 3
    assert VESICLE_LOW == 60 and VESICLE_HIGH == 80 and GRANULE_NM == 250

    c.rounded_rect(-8.3, -2.7, 7.6, 2.7, 1.0, fill=CYTO, color=MEMBRANE, width=1.4)
    c.polygon([(7.6, 2.7), (9.2, 2.7), (9.2, -2.7), (7.6, -2.7)], fill=tint(BLOOD, 0.7), color=BLOOD, width=0.8)
    c.text((8.4, -2.9), "blood", pos="below", color=BLOOD)

    er_patch(c, (-6.2, 0.3), 1.7, 1.4, sheets=3)
    vesicle(c, (-3.7, 0.1), 0.42)
    golgi_patch(c, (-1.3, 0.0), 1.5, 1.4, sacs=5)
    grain(c, (2.6, 0.0), 0.72, core=True)
    grain(c, (6.9, 0.0), 0.6, core=False)                 # the granule fusing at the membrane

    flow_arrow(c, [(-6.2, 0.3), (-3.7, 0.1), (-1.3, 0.0), (2.6, 0.0), (6.2, 0.0)])
    for dx in (-0.2, 0.2):
        c.circle((7.9 + dx, 0.0), 0.12, fill=tint("accent", 0.2), color="accent", width=0.4)

    # the fork to the lysosome
    c.spline([(-1.3, -0.9), (0.0, -1.7), (0.9, -2.0)], color=TAG, width=0.9)
    tag_flag(c, (-0.3, -1.4), (0.2, -0.9))
    c.circle((1.5, -2.0), 0.5, fill=tint("wall", 0.35), color="mutedtext", width=0.8)
    c.text((1.9, -2.2), "lysosome", pos="right")

    # the terms, where they act, set at stepped heights so the names do not run together
    c.text((-6.2, -1.2), "endoplasmic reticulum", pos="below", color=ER)
    c.text((-3.9, -2.4), "vesicle", pos="below")
    c.text((-1.3, -1.9), "Golgi apparatus", pos="below", color=GOLGI)
    c.text((2.9, -1.2), "secretory granule", pos="below")
    c.text((6.9, 1.3), "exocytosis", pos="above", color=BLOOD)
    c.text((-2.5, 2.4), "the secretory pathway", pos="above", color=FLOW)

    clock(c, (-1.3, 1.6), 0.4, hands=(0.5, 0.25), label="30 min")
    clock(c, (2.6, 1.6), 0.4, hands=(0.0, 0.17), label="2 h")
    clock(c, (5.0, 1.6), 0.4, hands=(0.0, 0.25), label="3 h")
