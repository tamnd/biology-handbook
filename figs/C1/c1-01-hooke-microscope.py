"""C1, Chapter 1, fig:hooke-microscope. Our drawing of Hooke's compound microscope: two lenses in a line, lit by a

lamp and a water globe. An instrument, drawn to show the parts. Not to scale.
"""

import math

from _c1_kit import lines
from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure


def lens(c, centre, half):
    cx, cy = centre
    pts = [(cx + half * math.cos(a), cy + 0.32 * half * math.sin(a))
           for a in [math.radians(t) for t in range(0, 361, 20)]]
    c.polygon(pts, color="accent", width=1.8)


@figure("c1-01-hooke-microscope", size=(w(0.7), 3.3),
        alt="A tall tube stands upright on a stand, with a lens at each end, both in the accent colour. The lower lens"
            " is near the object on a pin; the upper lens is near the eye. To the side a lamp shines through a round"
            " glass ball of water, which throws its light onto the object. Two lenses in a line make a compound"
            " microscope.")
def hooke_microscope(c):
    # the tube, held upright on a stand (outline from the plate in Micrographia, redrawn, not to scale)
    c.polygon([(1.1, 1.6), (2.3, 1.6), (2.3, 7.6), (1.1, 7.6)], color="ink", width=1.4)
    lens(c, (1.7, 7.5), 0.6)          # lens near the eye
    lens(c, (1.7, 1.7), 0.6)          # lens near the object
    c.segment((1.7, 7.9), (1.7, 8.3))                 # eye tube
    # the stand: a foot and a column that carries the tube
    c.segment((0.2, 0.2), (3.1, 0.2), width=1.6)
    c.polygon([(0.3, 0.2), (0.7, 0.2), (0.6, 4.6), (0.4, 4.6)], color="muted", width=1.0)
    c.segment((0.5, 4.6), (1.1, 3.0), color="muted")
    # the object on a pin, just below the lower lens
    c.segment((1.7, 1.2), (1.7, 0.2), color="muted")
    c.point((1.7, 1.25), r=1.8)
    # the lamp and the water globe that gather light onto the object
    c.circle((4.4, 1.25), 0.55, color="ink", width=1.2)               # water globe
    c.rounded_rect(5.7, 0.9, 6.3, 1.5, 0.12)                          # lamp body
    c.spline([(6.0, 1.5), (6.18, 1.95), (6.0, 2.3), (5.82, 1.95), (6.0, 1.5)], closed=True)  # flame
    for dy in (-0.15, 0.1):
        c.segment((5.65, 1.25 + dy), (4.95, 1.25 + dy * 0.6), color="muted", width=0.6)
    c.arrow((3.85, 1.25), (2.0, 1.25), color="muted")                 # the gathered light to the object
    # labels
    c.text((1.9, 0.5), "object", pos="right")
    c.segment((2.33, 1.75), (2.7, 2.3), color="muted", width=0.5)
    c.text((2.7, 2.4), "lens near the object", pos="right")
    c.text((2.45, 7.5), "lens near the eye", pos="right")
    lines(c, (5.2, 0.62), "lamp and water globe\\\\for light", pos="below")
    bio.not_to_scale(c, (5.2, 8.3))
