"""F1, Chapter 6, fig:spacing. Two proteins in their equal boxes. The centre-to-centre spacing is about 6 nm and each
protein is about 5 nm across, so the surfaces are less than a nanometre apart: the crowd nearly touches.
"""

from _f1_06 import CODE, blob, w  # noqa: F401
from bhb.figlib import bio, figure


@figure("f1-06-spacing", size=(w(0.8), 2.5), aspect="equal",
        alt="Two rounded protein shapes, each about five nanometres across, sit side by side in their own square"
            " boxes drawn with dashed edges. A double-headed arrow runs from the centre of one protein to the centre"
            " of the other and is labelled about six nanometres. The gap between the two surfaces is a thin strip,"
            " less than one nanometre, marked as water. A scale bar of five nanometres sits below. The drawing shows"
            " the proteins nearly touch, because the spacing is only a little more than one protein width.")
def spacing(c):
    # the unit of the canvas is one nanometre: proteins 5 nm wide in boxes of 6 nm
    for x, seed in ((3, 1.0), (9, 2.6)):
        c.path([(x - 3, 0), (x + 3, 0), (x + 3, 6), (x - 3, 6)], closed=True, color="muted", width=0.8, dash="dashed")
        blob(c, x, 3, 2.62, seed=seed, width=1.2)
        c.point((x, 3), color="ink", r=1.4)
        c.segment((x, 3), (x, 6.6), color="accent", width=0.6, dash="dotted")
    c.segment((3, 6.6), (9, 6.6), color="accent", width=1.0, arrow="<->")
    c.text((6, 7.0), "\\strut about 6 nm", size="footnotesize", color="accent")
    # the thin film of water between the surfaces
    c.segment((6, -0.35), (6, 1.2), color="muted", width=0.7)
    c.text((6, -0.7), "\\strut water", size="footnotesize", color="mutedtext")
    bio.scale_bar(c, (0, -0.6), 5.0, text="5 nm")
