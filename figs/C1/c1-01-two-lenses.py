"""C1, Chapter 1, fig:two-lenses. A light microscope as a ray diagram: the objective makes a large image, and the

eyepiece enlarges it again. The two magnifications multiply. Not to scale.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

OBJECTIVE, IMAGE, EYEPIECE = 2.2, 6.0, 7.3      # the heights of the parts
OBJ, EYE = 40, 10                      # the objective and the eyepiece of ex:magnification
assert OBJ * EYE == 400


def lens(c, cy, rx, color="ink"):
    pts = [(rx * math.cos(a), cy + 0.22 * math.sin(a)) for a in [math.radians(t) for t in range(0, 361, 15)]]
    c.polygon(pts, color=color, width=1.3)



@figure("c1-01-two-lenses", size=(w(0.9), 3.3),
        alt="A ray diagram of a light microscope, drawn up the page. A small object arrow sits below the objective"
            " lens, which forms a larger, inverted image higher in the tube, in the accent colour. Above it the"
            " eyepiece lens sends the rays to the eye. The total magnification is forty times ten, which is four"
            " hundred. Not to scale.")
def two_lenses(c):
    eye = 9.05
    c.segment((0, 0.4), (0, eye - 0.1), color="muted", width=0.5, dash="dashed")   # the optical axis
    tip, f = 0.4, (OBJECTIVE - 1.0, IMAGE - OBJECTIVE)       # the object below the objective, the image above it
    img = -tip * f[1] / f[0]
    c.arrow((0, 1.0), (tip, 1.0), color="ink")
    lens(c, OBJECTIVE, 1.5)
    lens(c, EYEPIECE, 2.1)
    # the enlarged, inverted image inside the tube, in the accent
    c.arrow((0, IMAGE), (img, IMAGE), color="accent", width=1.3)
    # two rays from the tip of the object: both cross at the tip of the image, go on to the eyepiece, and leave it side
    # by side, along the line from the tip of the image through the middle of the eyepiece
    slope = -img / (EYEPIECE - IMAGE)
    for x in (0.0, tip):
        x2 = x + (img - x) * (EYEPIECE - OBJECTIVE) / (IMAGE - OBJECTIVE)
        c.polyline([(tip, 1.0), (x, OBJECTIVE), (x2, EYEPIECE), (x2 + slope * (eye - EYEPIECE), eye)], color="ink",
                   width=0.6)
    c.arc((0, eye + 0.5), 0.5, 200, 340, color="ink", width=1.2)            # the eye
    c.point((0, eye + 0.35), r=1.2)
    # labels
    c.text((0.5, 1.0), "object", pos="right")
    c.text((1.65, OBJECTIVE), "objective", pos="right")
    c.text((2.25, EYEPIECE), "eyepiece", pos="right")
    c.text((0.7, eye + 0.35), "eye", pos="right")
    c.text((img - 0.15, IMAGE), "image", pos="left", color="accent")
    c.label((1.3, 4.6), r"40\times 10 = 400", pos="right")
