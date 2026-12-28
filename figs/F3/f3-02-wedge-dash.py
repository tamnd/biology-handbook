"""F3, Chapter 2, fig:f3-02-wedge-dash. One carbon with two bonds in the plane, a wedge and a hashed wedge."""

from _f3_kit import CODE, Mol, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-wedge-dash", size=(3.95, 2.0),
        alt="One central carbon with four bonds. Two bonds are plain lines going up to the left and up to the"
            " right, each labelled in the plane. A third bond goes down to the right as a solid filled triangle,"
            " wide at the far end, labelled comes toward you. A fourth bond goes down to the left as a row of"
            " short parallel dashes, a hashed wedge, labelled goes behind. A line above reads: two wedges give a"
            " shape in space.")
def wedge_dash(c):
    inch(c)
    m = Mol(c, (0, 0), "C1 0,0; C2 C1 145; C3 C1 35; C4 C1 -50 >; C5 C1 -130 /", b=0.6, width=1.4)
    c.point((0, 0), r=2.0)
    c.text((-0.56, 0.38), "in the plane", pos="left", color="muted")
    c.text((0.56, 0.38), "in the plane", pos="right", color="muted")
    c.text((0.45, -0.46), "comes toward you", pos="right", color="accent")
    c.text((-0.45, -0.46), "goes behind", pos="left", color="accent")
    c.text((0, 0.72), "two wedges give a shape in space", pos="center")
