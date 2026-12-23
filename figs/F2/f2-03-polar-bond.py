"""F2, Chapter 3, fig:polar-bond. An even bond and a polar one: in the polar bond the shared pair pools towards the
atom that pulls harder."""

from _f2_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f2-03-polar-bond", size=(w(0.85), 2.3), aspect="auto",
        alt="Two bonds side by side. On the left, H to H: the shared pair of dots sits exactly in the middle, and the"
            " bond is marked even, no charge. On the right, O to H: the shared pair sits closer to the oxygen, the"
            " oxygen end is marked with a small delta-minus and the hydrogen end with a small delta-plus. A shaded"
            " cloud of the shared pair is drawn pooled towards the oxygen.")
def polar_bond(c):
    # even bond, left
    c.text((-0.5, 0.0), "H", pos="center")
    c.text((0.5, 0.0), "H", pos="center")
    c.circle((0.0, 0.0), 0.22, color="muted", width=0.5, fill=tint("ink", 0.85))
    c.point((-0.05, 0.0), r=1.4)
    c.point((0.05, 0.0), r=1.4)
    c.text((0.0, -0.75), "even: no charge", pos="center", size="footnotesize", color="mutedtext")

    # polar bond, right
    ox = (2.2, 0.0)
    hx = (3.5, 0.0)
    pool = (2.55, 0.0)
    c.circle(pool, 0.3, color="muted", width=0.5, fill=tint("ink", 0.8))
    c.text(ox, "O", pos="center")
    c.text(hx, "H", pos="center")
    c.point((2.5, 0.0), r=1.4)
    c.point((2.6, 0.0), r=1.4)
    c.label((2.2, 0.42), r"\delta^{-}", pos="above", size="footnotesize")
    c.label((3.5, 0.42), r"\delta^{+}", pos="above", size="footnotesize")
    c.text((2.85, -0.75), "polar: a small charge at each end", pos="center", size="footnotesize", color="mutedtext")
