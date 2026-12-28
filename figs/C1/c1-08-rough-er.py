"""C1, Chapter 8, fig:rough-er. A sheet of the endoplasmic reticulum, folded in flattened sacs, with ribosomes as
dots on the outer (rough) face and a bare (smooth) patch. One ribosome is cut open to show a new chain threading
through a channel in the membrane into the lumen. Drawn to scale: one unit is one nanometre, with a 500 nm bar.

The sizes come from a standard cell-biology text (alberts2023): the membrane is about 5 nm thick and a ribosome is
about 25 to 30 nm wide. A drawing of our own, not a copy of any figure."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_08 import CARGO, ER, RIBO, big_ribosome, lead, ribosomes, sac


CODE = "C1"

MEMBRANE_NM = 5         # the thickness of the membrane, about 5 nm (alberts2023)
RIBO_NM = 28            # a ribosome is about 25 to 30 nm wide (alberts2023)
LUMEN_NM = 45           # the space inside a flattened sac
BAR_NM = 500            # the scale bar


@figure("c1-08-rough-er", size=(3.7, 2.35),
        alt="A stack of flat parallel membrane sheets, each studded on its outer face with small dark dots. The dots "
            "are ribosomes. Between the sheets is a narrow space marked as the inside.")
def rough_sheets(c):
    inches(c, 3.7, 2.35)
    # Three flat sacs, cut across, with ribosomes on the face towards the cytosol.
    x = np.linspace(0.12, 2.1, 40)
    rows = [np.stack([x, y + 0.035 * np.sin(2.6 * x + k)], axis=1) for k, y in enumerate((1.72, 1.17, 0.62))]
    for line in rows:
        sac(c, line, 0.17, width=1.1)
        ribosomes(c, line, 0.085 + 0.036, r=0.034, step=0.125, start=0.12)
    c.text((1.1, 2.1), "cytosol", pos="center", color="muted")
    lead(c, (1.1, 0.3), (1.1, 0.6))
    c.text((1.1, 0.3), "narrow space inside", pos="below", gap=1.5, color=ER)
    # One ribosome, enlarged.
    big, r = np.array([2.85, 1.2]), 0.66
    spot = rows[1][int(0.885 * 39)] + [0, 0.12]
    for a in (118, 242):
        t = np.radians(a)
        c.segment(spot + [0.02, 0.05 * np.sign(np.sin(t))], big + r * np.array([np.cos(t), np.sin(t)]), color="muted", width=0.5)
    c.circle(big, r, fill="white", color="muted", width=1.0)
    y0 = big[1] - 0.1
    h = np.sqrt(r ** 2 - 0.1 ** 2)
    t = np.linspace(180 + np.degrees(np.arcsin(0.1 / r)), 360 - np.degrees(np.arcsin(0.1 / r)), 40)
    c.polygon([(big[0] + r * np.cos(np.radians(a)), big[1] + r * np.sin(np.radians(a))) for a in t],
              fill=tint(ER, 0.8), color=None)
    for s in (-1, 1):
        c.segment((big[0] + s * h, y0), (big[0] + s * 0.05, y0), color=ER, width=3.0)
    big_ribosome(c, (big[0], y0 + 0.24), 0.22)
    c.path(shape.spline(np.array([(big[0], y0 + 0.2), (big[0], y0 - 0.06), (big[0] + 0.07, y0 - 0.16), (big[0] - 0.06, y0 - 0.25),
                                  (big[0] + 0.05, y0 - 0.36)])), color=CARGO, width=1.8)
    c.circle(big, r, color="muted", width=1.0)
    lead(c, (big[0], 2.0), (big[0], y0 + 0.48))
    c.text((big[0], 2.0), "ribosome", pos="above", gap=1.5, color=RIBO)
    lead(c, (big[0], 0.4), (big[0] + 0.02, y0 - 0.32))
    c.text((big[0], 0.4), "new chain", pos="below", gap=1.5, color=CARGO)
