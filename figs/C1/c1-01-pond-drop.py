"""C1, Chapter 1, fig:pond-drop. A round field of view with the kinds of single living thing a learner may really see

in a drop of green pond water at about 100 to 400 times: a ciliate, an alga, a bacterium, a thread and a grain of grit.
"""

import math

from _c1_01 import CODE, field, w  # noqa: F401
from bhb.figlib import bio, figure, tint

R = 180                                 # the radius of the field of view, in micrometres
BAR = 50
assert BAR == 50 and R > 0


def slipper(c, cx, cy, length, width, ang):
    a = math.radians(ang)
    pts = []
    for t in range(0, 360, 15):
        tr = math.radians(t)
        ex = (length / 2) * math.cos(tr) * (1 + 0.12 * math.cos(2 * tr))
        ey = (width / 2) * math.sin(tr)
        pts.append((cx + ex * math.cos(a) - ey * math.sin(a), cy + ex * math.sin(a) + ey * math.cos(a)))
    c.spline(pts, color="ink", width=1.1, closed=True, fill=tint("ink", 0.94))
    for i in range(0, len(pts), 2):                       # the cilia, short hairs round the edge
        px, py = pts[i]
        nx, ny = px - cx, py - cy
        d = math.hypot(nx, ny) or 1
        c.segment((px, py), (px + 6 * nx / d, py + 6 * ny / d), color="muted", width=0.5)


@figure("c1-01-pond-drop", size=(w(0.8), 3.0),
        alt="A round field of view as through a small microscope, with five living or non-living things numbered one"
            " to five: a slipper-shaped ciliate with hairs, a round green alga with inner grains, a thread of several"
            " cells, an angular grain of grit, and a tiny rod bacterium at the edge of what can be seen, which is"
            " ringed in the accent colour. A scale bar of 50 micrometres.")
def pond_drop(c):
    field(c, (0, 0), R)
    # 1: a slipper-shaped ciliate
    slipper(c, -70, 45, 115, 48, 25)
    c.text((-70, 45), "1", pos="center", size="footnotesize")
    # 2: a round green alga with inner grains
    c.circle((72, -35), 15, color="ink", width=1.1, fill=tint("ink", 0.9))
    for dx, dy in ((-5, 3), (4, 5), (6, -4), (-3, -5), (0, 0)):
        c.circle((72 + dx, -35 + dy), 2.6, color=None, fill=tint("ink", 0.55))
    c.text((72, -56), "2", pos="below", size="footnotesize")
    # 3: a rod bacterium at the edge, the hard-to-see one, in the accent
    c.rounded_rect(104, 19.2, 110, 20.8, 0.8, color="accent", width=1.3, fill=tint("accent", 0.6))
    c.circle((107, 20), 11, color="accent", width=1.0)
    c.text((107, 34), "3", pos="above", size="footnotesize", color="accent")
    # 4: a thread of several cells (a simple alga)
    for k in range(4):
        c.rounded_rect(28 + k * 16, 78, 42 + k * 16, 94, 3, color="ink", width=1.0, fill=tint("ink", 0.93))
    c.text((60, 100), "4", pos="above", size="footnotesize")
    # 5: a grain of grit, angular, for contrast
    grit = [(-78, -70), (-58, -78), (-46, -62), (-58, -48), (-76, -52)]
    c.polygon(grit, color="muted", width=1.0, fill=tint("ink", 0.8))
    c.text((-62, -90), "5", pos="below", size="footnotesize")
    bio.scale_bar(c, (-R * 0.5, -R - 18), BAR)
