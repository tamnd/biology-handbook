"""F12, Chapter 4, fig:f12-04-two-doors (02-taste-has-a-back-door.md). A head cut open from the side: a smell reaches one patch by the nostril and from the mouth."""

import numpy as np
from _f12_04 import AIR, BLUE, CLAY, GOLD, GREEN, GUT, SKIN, STEEL, closed, lead, line, put, say, sh, tint, w

from bhb.figlib import figure

W, H = w(1), 3.3


@figure("f12-04-two-doors", size=(W, H), aspect="equal",
        alt="A head cut open from the side. An arrow from a spoon goes through the nostril to a patch at the top of the nose, the front door. A second arrow goes from the mouth round behind the soft roof of the mouth to the same patch, the back door.")
def draw(c):
    c.view(0, W, 0, H)
    q = put(2.62, 1.76, 2.86)
    skin = [(-0.15, -0.60), (-0.15, -0.49), (-0.30, -0.455), (-0.385, -0.40), (-0.385, -0.33), (-0.375, -0.29), (-0.412, -0.262), (-0.400, -0.230), (-0.355, -0.226)]
    up = [(-0.355, -0.196), (-0.402, -0.192), (-0.418, -0.165), (-0.392, -0.12), (-0.475, -0.09), (-0.455, -0.045), (-0.40, 0.06), (-0.405, 0.14), (-0.375, 0.29), (-0.26, 0.44), (-0.04, 0.52), (0.21, 0.48),
          (0.39, 0.31), (0.445, 0.09), (0.40, -0.12), (0.30, -0.27), (0.265, -0.42), (0.29, -0.60)]
    low, high = sh.spline(skin, 8), sh.spline(up, 8)
    c.polygon(q(np.vstack([low, [(-0.34, -0.226), (-0.34, -0.196)], high])), fill=SKIN, color=None)
    c.path(q(low), color="ink", width=1.2)
    c.path(q(high), color="ink", width=1.2)
    # the hollows: the nose, the mouth, the throat
    nose = closed((-0.435, -0.112), (-0.40, -0.060), (-0.365, 0.02), (-0.29, 0.085), (-0.15, 0.105), (-0.03, 0.055), (0.07, -0.04), (0.135, -0.13), (0.02, -0.13), (-0.10, -0.115), (-0.25, -0.118), (-0.38, -0.125))
    throat = sh.tube(sh.spline([(0.040, -0.085), (0.095, -0.19), (0.095, -0.32), (0.09, -0.46), (0.11, -0.62)], 10), np.linspace(0.12, 0.085, 41))
    mouth = closed((-0.352, -0.205), (-0.33, -0.182), (-0.20, -0.172), (-0.06, -0.185), (0.02, -0.235), (0.09, -0.26), (0.09, -0.36), (0.0, -0.35), (-0.20, -0.31), (-0.335, -0.27), (-0.352, -0.225))
    for p in (nose, throat, mouth):
        c.polygon(q(p), fill=AIR, color="ink", width=1.8)
    for p in (nose, throat, mouth):
        c.polygon(q(p), fill=AIR, color=None)
    c.polygon(q([(-0.41, -0.196), (-0.34, -0.196), (-0.33, -0.227), (-0.41, -0.228)]), fill=AIR, color=None)
    # the tongue, the teeth, the soft end of the roof
    c.polygon(q(closed((-0.310, -0.275), (-0.27, -0.232), (-0.12, -0.226), (0.0, -0.285), (0.045, -0.38), (0.03, -0.46), (-0.08, -0.43), (-0.22, -0.37), (-0.32, -0.31))), fill=GUT, color="ink", width=1.0)
    c.polygon(q([(-0.350, -0.178), (-0.313, -0.178), (-0.322, -0.222), (-0.339, -0.222)]), fill="white", color="ink", width=0.7)
    c.polygon(q([(-0.352, -0.292), (-0.318, -0.288), (-0.324, -0.240), (-0.340, -0.240)]), fill="white", color="ink", width=0.7)
    # the patch
    line(c, *q([(-0.245, 0.094), (-0.17, 0.103), (-0.095, 0.086)]), color=tint(GREEN, 0.05), width=6.0)
    # the spoon with food
    y = 1.12
    c.polygon([(0.10, y - 0.035), (0.72, y - 0.02), (0.72, y + 0.02), (0.10, y + 0.035)], fill=STEEL, color="ink", width=0.8)
    c.polygon(closed((0.80, y + 0.13), (0.90, y + 0.19), (1.03, y + 0.18), (1.12, y + 0.10), (0.95, y + 0.03)), fill=tint(GOLD, 0.2), color="ink", width=0.8)
    c.polygon(closed((0.68, y), (0.80, y + 0.08), (1.00, y + 0.08), (1.18, y + 0.06), (1.05, y - 0.06), (0.86, y - 0.07)), fill=STEEL, color="ink", width=0.9)
    # the two ways
    front = [(1.02, 1.36), (1.22, 1.44), *[tuple(v) for v in q([(-0.41, -0.085), (-0.355, -0.01), (-0.255, 0.052)])]]
    back = [tuple(v) for v in q([(-0.25, -0.202), (-0.08, -0.206), (0.035, -0.262), (0.092, -0.20), (0.055, -0.075), (-0.025, 0.015), (-0.09, 0.055)])]
    line(c, *front, color=tint(BLUE, 0.0), width=2.2, arrow="->")
    line(c, *back, color=tint(CLAY, 0.0), width=2.2, arrow="->")
    say(c, 0.08, 2.02, "the front door", pos="right", gap=0)
    lead(c, (0.92, 1.90), (1.20, 1.50))
    say(c, 4.16, 1.30, "the back door", pos="right", gap=0)
    lead(c, (4.10, 1.30), tuple(q([(0.105, -0.17)])[0]))
    say(c, 4.16, 2.42, "the patch", pos="right", gap=0)
    lead(c, (4.10, 2.42), tuple(q([(-0.15, 0.125)])[0]))
    say(c, 4.16, 0.62, "the tongue", pos="right", gap=0)
    lead(c, (4.10, 0.62), tuple(q([(-0.02, -0.36)])[0]))
    say(c, 0.08, 0.76, "food", pos="right", gap=0)
    lead(c, (0.44, 0.84), (0.86, 1.03))
