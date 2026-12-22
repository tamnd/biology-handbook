"""C1, Chapter 15, fig:summary-life-and-death. A balance of birth against ordered death. When the two match, the
tissue is steady. When ordered death fails, the balance tips and cells build up: cancer. Death by injury is a
different thing, a cell that bursts, set apart because it is not ordered. Our own schematic, not to scale."""

import numpy as np

from bhb.figlib import figure

from _c1_15 import (CODE, DEATH, KEY, bursting_cell, living_cell, parcels)  # noqa: F401
from bhb.figlib import bio


def balance(c, cx, cy, tilt, color="ink", L=2.1):
    """A balance: a fulcrum, a post, and a beam tilted by `tilt` radians (positive tips the right pan down). Gives
    back the two pan centres."""
    c.polygon([(cx - 0.45, cy), (cx + 0.45, cy), (cx, cy + 0.9)], fill="white", color=color, width=1.0)
    pivot = (cx, cy + 0.9)
    d = np.array([np.cos(tilt), -np.sin(tilt)])
    le = (pivot[0] - L * d[0], pivot[1] + L * d[1])
    re = (pivot[0] + L * d[0], pivot[1] - L * d[1])
    c.segment(le, re, color=color, width=1.6)
    drop = 0.9
    lp = (le[0], le[1] - drop)
    rp = (re[0], re[1] - drop)
    for e, p in ((le, lp), (re, rp)):
        c.segment(e, p, color=color, width=0.5)
        c.arc(p, 0.55, 200, 340, color=color, width=0.9)
    return lp, rp


@figure("c1-15-summary-life-and-death", size=(5.1, 3.2),
        alt="A balance beam. On the left pan, cells dividing, labelled birth. On the right pan, cells packed into "
            "sealed parcels, labelled ordered death. The beam is level, labelled steady tissue. Below left, a tipped "
            "beam with the death pan light and the birth pan heavy and full, labelled cancer, cells that do not "
            "stop. Below right, set apart by a dashed line, a cell bursting, labelled death by injury, not ordered.")
def summary_life_and_death(c):
    # the central idea: birth balances ordered death, so the tissue holds steady
    lp, rp = balance(c, 0, 3.2, 0.0, color=KEY)
    living_cell(c, lp, 0.3, nucleus=False)
    living_cell(c, (lp[0] + 0.45, lp[1]), 0.3, nucleus=False)
    parcels(c, rp, 0.55, n=4, nucleus=False)
    c.text((lp[0] - 0.2, lp[1] + 1.0), "birth", pos="above")
    c.text((rp[0] + 0.2, rp[1] + 1.0), "ordered death", pos="above")
    c.text((0, 2.0), "steady tissue", pos="below", color=KEY)
    # broken state one: ordered death fails, so the balance tips and cells build up
    lp2, rp2 = balance(c, -3.3, -2.4, 0.42)
    for dx in (-0.4, 0.0, 0.4, -0.2, 0.2):
        living_cell(c, (lp2[0] + dx, lp2[1] + abs(dx) * 0.2), 0.26, nucleus=False)
    c.text((lp2[0], lp2[1] - 0.9), "build up", pos="below")
    c.text((rp2[0], rp2[1] + 0.7), "death fails", pos="above", color=DEATH)
    c.text((-3.3, -3.6), "cancer: cells that do not stop", pos="below")
    # set apart: death by injury, which is not ordered
    c.segment((1.9, -4.0), (1.9, 0.6), color="muted", width=0.6, dash="dashed")
    bursting_cell(c, (4.3, -1.6), 0.9)
    c.text((4.3, -3.0), "death by injury", pos="below")
    c.text((4.3, -3.6), "(not ordered)", pos="below")
    bio.not_to_scale(c, (4.3, 0.4), pos="above")
