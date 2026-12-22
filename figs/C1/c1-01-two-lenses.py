"""C1, Chapter 1, fig:two-lenses. A light microscope as a ray diagram: the objective makes a large image, and the

eyepiece enlarges it again. The two magnifications multiply. Not to scale.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure

OBJ, EYE = 40, 10                      # the objective and the eyepiece of ex:magnification
assert OBJ * EYE == 400


def lens(c, cy, rx, color="ink"):
    pts = [(rx * math.cos(a), cy + 0.22 * math.sin(a)) for a in [math.radians(t) for t in range(0, 361, 15)]]
    c.polygon(pts, color=color, width=1.3)
    c.segment((0, cy - 0.22), (0, cy + 0.22), color="muted", width=0.5)


@figure("c1-01-two-lenses", size=(w(0.9), 3.3),
        alt="A ray diagram of a light microscope, drawn up the page. A small object arrow sits below the objective"
            " lens, which forms a larger, inverted image higher in the tube, in the accent colour. Above it the"
            " eyepiece lens sends the rays to the eye. The total magnification is forty times ten, which is four"
            " hundred. Not to scale.")
def two_lenses(c):
    c.segment((0, 0.4), (0, 9.4), color="muted", width=0.5, dash="dashed")   # the optical axis
    # the object, a small arrow below the objective
    c.arrow((0, 1.0), (0.45, 1.0), color="ink")
    lens(c, 2.2, 1.5)                                                        # objective
    lens(c, 7.3, 1.2)                                                        # eyepiece
    # the enlarged, inverted image inside the tube, in the accent
    c.arrow((0, 6.0), (-1.25, 6.0), color="accent", width=1.3)
    # rays from the object tip through the objective to the image tip
    tip, img = (0.45, 1.0), (-1.25, 6.0)
    c.segment(tip, (0.45, 2.2), color="ink", width=0.6)
    c.segment((0.45, 2.2), img, color="ink", width=0.6)
    c.segment(tip, img, color="ink", width=0.6)                             # chief ray through the centre
    # rays from the image through the eyepiece to the eye
    eye = (0, 9.2)
    c.segment(img, (-1.25, 7.3), color="ink", width=0.6)
    c.segment((-1.25, 7.3), eye, color="ink", width=0.6)
    c.segment(img, (0, 7.3), color="ink", width=0.6)
    c.segment((0, 7.3), eye, color="ink", width=0.6)
    c.arc((0, 9.7), 0.5, 200, 340, color="ink", width=1.2)                  # the eye
    c.point((0, 9.55), r=1.2)
    # labels
    c.text((0.5, 1.0), "object", pos="right")
    c.text((1.6, 2.2), "objective", pos="right")
    c.text((1.3, 7.3), "eyepiece", pos="right")
    c.text((0.2, 9.9), "eye", pos="above")
    c.text((-1.4, 6.0), "image", pos="left", color="accent")
    c.label((1.6, 5.0), r"40\times 10 = 400", pos="right")
