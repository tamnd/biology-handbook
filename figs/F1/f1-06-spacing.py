"""F1, Chapter 6, fig:spacing. Two proteins in their equal boxes. The centre-to-centre spacing is about 6 nm and each

protein is about 5 nm across, so the surfaces are less than a nanometre apart: the crowd nearly touches.
"""

from _f1_06 import CODE, blob, w  # noqa: F401
from bhb.figlib import bio, figure

SCALE = 1.4                     # canvas units per nanometre
PROT = 5.0                      # protein width, nm
GAP = 6.0                       # centre-to-centre spacing, nm


@figure("f1-06-spacing", size=(w(0.8), 2.3), aspect="equal",
        alt="Two rounded protein shapes, each about five nanometres across, sit side by side in their own square"
            " boxes drawn with dashed edges. A double-headed arrow runs from the centre of one protein to the centre"
            " of the other and is labelled about six nanometres. The gap between the two surfaces is a thin strip,"
            " less than one nanometre, marked as water. A scale bar of five nanometres sits below. The drawing shows"
            " the proteins nearly touch, because the spacing is only a little more than one protein width.")
def spacing(c):
    r = 0.5 * PROT * SCALE
    half = 0.5 * GAP * SCALE
    cy = 5.0
    cx = [5.0, 5.0 + GAP * SCALE]
    # the equal boxes
    for x in cx:
        c.rounded_rect(x - half, cy - half, x + half, cy + half, 0.1, color="muted", width=0.8, dash="dashed")
    # the two proteins
    blob(c, cx[0], cy, r, seed=1.0, width=1.3)
    blob(c, cx[1], cy, r, seed=4.0, width=1.3)
    # the centre-to-centre arrow
    c.segment((cx[0], cy + r + 1.2), (cx[1], cy + r + 1.2), color="ink", width=1.0, arrow="<->")
    c.text(((cx[0] + cx[1]) / 2, cy + r + 1.5), "about 6 nm", pos="above", size="footnotesize")
    # the thin film of water between the surfaces
    c.text(((cx[0] + cx[1]) / 2, cy - r - 0.9), "water", pos="below", size="footnotesize", color="mutedtext")
    bio.scale_bar(c, (cx[0] - half, cy - half - 1.6), PROT * SCALE, text="5 nm")
