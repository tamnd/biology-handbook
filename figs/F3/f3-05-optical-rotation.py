"""F3, Chapter 5, fig:optical-rotation. A polarimeter. Plane-polarised light enters a tube of one enantiomer, and the
plane of vibration leaves turned through an angle. The two enantiomers turn it by equal angles in opposite senses."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure


@figure("f3-05-optical-rotation", size=(w(1), 2.3),
        alt="A polarimeter drawn left to right along a beam. A light source, then a polariser that leaves the light"
            " vibrating in one vertical plane, shown as a vertical double arrow. Then a tube holding one enantiomer."
            " After the tube the plane of vibration has turned, shown as a tilted double arrow next to a faint"
            " vertical reference line, with the turn angle marked alpha. A detector sits at the end.")
def optical_rotation(c):
    y = 0.0
    c.segment((-4.3, y), (4.3, y), color="muted", width=0.8, dash="dashed")
    # source
    c.circle((-3.9, y), 0.28, fill="light", color="ink", width=1.1)
    c.text((-3.9, -0.75), "light", pos="below")
    # polariser
    c.segment((-2.9, -0.55), (-2.9, 0.55), color="ink", width=1.6)
    c.text((-2.9, -0.75), "polariser", pos="below")
    # the vertical plane of vibration after the polariser
    c.arrow((-2.2, -0.5), (-2.2, 0.5), color="accent", width=1.1, both=True)
    # the sample tube
    c.rounded_rect(-1.3, -0.5, 1.6, 0.5, 0.18, fill="white", color="ink", width=1.2)
    c.text((0.15, 0.24), "one enantiomer", pos="center", size="footnotesize")
    c.text((0.15, -0.75), "sample tube", pos="below")
    # the plane leaves turned: a faint vertical reference and a tilted arrow
    c.segment((2.5, -0.5), (2.5, 0.5), color="muted", width=0.8, dash="dashed")
    c.arrow((2.5 - 0.32, -0.42), (2.5 + 0.32, 0.42), color="accent", width=1.1, both=True)
    c.arc((2.5, 0.0), 0.5, 55, 90, color="ink", width=1.0)
    c.label((2.72, 0.66), r"\alpha", pos="above")
    # detector
    c.segment((3.7, -0.5), (3.7, 0.5), color="ink", width=1.6)
    c.text((3.7, -0.75), "detector", pos="below")
