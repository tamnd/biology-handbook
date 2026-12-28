"""F2, Chapter 3, fig:polar-bond. An even bond and a polar one: in the polar bond the shared pair pools towards the
atom that pulls harder."""

from _f2_03 import even_bond, polar_bond as polar, w
from bhb.figlib import figure


@figure("f2-03-polar-bond", size=(w(0.85), 1.5),
        alt="Two bonds side by side. On the left, H to H: the shared pair of dots sits exactly in the middle, and the"
            " bond is marked even, no charge. On the right, O to H: the shared pair sits closer to the oxygen, the"
            " oxygen end is marked with a small delta-minus and the hydrogen end with a small delta-plus. A shaded"
            " cloud of the shared pair is drawn pooled towards the oxygen.")
def polar_bond(c):
    even_bond(c, 0.8, 0.0, s=1.4)
    c.text((0.8, -0.45), "even: no charge", pos="below")
    polar(c, 3.0, 0.0, s=1.4)
    c.text((3.0, -0.45), "polar: a small charge at each end", pos="below")
