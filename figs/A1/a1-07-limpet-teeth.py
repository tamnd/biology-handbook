"""A1, Chapter 7, fig:a1-07-limpet-teeth (05). A limpet on its rock, one tooth with its fibres, and the pull test of Barber, Lu and Pugno."""

import numpy as np

from _a1_07 import CODE, GREY, PALE, SHADE, head, lead, oval, say, smooth, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95


@figure("a1-07-limpet-teeth", size=(W, H), aspect="equal",
        alt="Three pictures. Left, a limpet from the side on a rock: under the cap shell a ribbon with small teeth touches the rock at the head. Middle, one curved tooth with "
            "many thin fibres along its length; a bar gives about 0.1 millimetres. Right, a sample cut from a tooth, narrow in the middle, held at both ends and pulled. Below, a scale "
            "of tensile strength in gigapascals from 0 to 7: spider silk up to 4.5, limpet tooth 3.0 to 6.5 with the mean at 4.9, and a carbon fibre at 6.5.")
def teeth(c):
    c.view(0, W, 0, H)
    # the limpet
    c.polygon([(0.05, 1.42), (1.80, 1.42), (1.74, 1.55), (0.12, 1.56)], fill=GREY, color=None)
    c.polygon(smooth([(0.30, 1.68), (0.42, 1.78), (1.40, 1.78), (1.52, 1.60), (1.30, 1.57), (0.62, 1.57), (0.50, 1.63)]), fill=PALE, color="ink", width=0.7)
    c.polygon(np.vstack([sh.spline(np.array([(0.22, 1.66), (0.46, 1.93), (0.82, 2.18), (1.22, 1.98), (1.62, 1.64)]), 12), [(1.52, 1.64), (0.34, 1.68)]]), fill="white", color="ink", width=1.4)
    for u, v in ((0.44, 1.80), (0.66, 1.74), (0.94, 1.72), (1.22, 1.72)):
        c.segment((0.80 + (u - 0.80) * 0.12, 2.12), (u, v - 0.02), color="ink", width=0.4)
    rib = sh.resample(sh.spline(np.array([(0.80, 1.72), (0.56, 1.71), (0.42, 1.66), (0.40, 1.585)]), 12), 16)
    c.path(rib, color="accent", width=2.2)
    n = sh.normals(rib)
    n = n * np.sign(-n[0, 1])
    for k in range(5, 16):
        c.segment(rib[k], rib[k] + n[k] * 0.055, color="accent", width=1.0)
    head(c, 0.92, H - 0.14, "limpet")
    say(c, 0.92, 1.25, "ribbon of teeth")
    # one tooth
    mid = sh.spline(np.array([(2.44, 1.66), (2.40, 1.94), (2.54, 2.26), (2.86, 2.42)]), 14)
    wide = np.interp(np.linspace(0, 1, len(mid)), [0, 0.5, 0.85, 1], [0.44, 0.36, 0.20, 0.02])
    c.polygon(sh.tube(mid, wide), fill=SHADE, color="ink", width=1.0)
    nn = sh.normals(mid)
    for f in np.linspace(-0.40, 0.40, 9):
        z = mid + nn * (wide * f)[:, None]
        c.path(z[2:-4], color="accent", width=0.5)
    head(c, 2.62, H - 0.14, "one tooth")
    c.segment((3.02, 1.50), (3.02, 2.46), color="ink", width=1.6)
    say(c, 3.08, 1.98, "0.1~mm", pos="right")
    say(c, 2.62, 1.25, "fibres of goethite")
    # the pull test
    x = 4.50
    half = [(-0.62, 0.17), (-0.36, 0.17), (-0.20, 0.055), (0.20, 0.055), (0.36, 0.17), (0.62, 0.17)]
    pts = [(x + u, 2.02 + v) for u, v in half] + [(x + u, 2.02 - v) for u, v in half[::-1]]
    c.polygon(pts, fill=SHADE, color="ink", width=1.0)
    for v in (-0.03, 0.0, 0.03):
        c.segment((x - 0.60, 2.02 + v), (x + 0.60, 2.02 + v), color="accent", width=0.4)
    c.arrow((x - 0.64, 2.02), (x - 0.79, 2.02), width=2.0)
    c.arrow((x + 0.64, 2.02), (x + 0.79, 2.02), width=2.0)
    head(c, x, H - 0.14, "pull test")
    say(c, x, 1.25, "force at the break")
    # the scale
    x0, k = 1.62, 0.44
    c.segment((x0, 0.40), (x0 + 7.4 * k, 0.40), color="ink", width=0.9)
    for v in range(0, 8):
        c.segment((x0 + v * k, 0.40), (x0 + v * k, 0.36), color="ink", width=0.9)
        say(c, x0 + v * k, 0.27, str(v))
    say(c, W - 0.04, 0.08, "tensile strength in GPa", pos="left")
    say(c, x0 - 0.10, 0.98, "spider silk", pos="left")
    c.segment((x0, 0.98), (x0 + 4.5 * k, 0.98), color="ink", width=1.0, dash="dashed")
    c.circle((x0 + 4.5 * k, 0.98), 0.035, fill="ink", color=None)
    say(c, x0 - 0.10, 0.76, "limpet tooth", pos="left")
    c.segment((x0 + 3.0 * k, 0.76), (x0 + 6.5 * k, 0.76), color="accent", width=5.0)
    c.circle((x0 + 4.9 * k, 0.76), 0.045, fill="white", color="ink", width=1.0)
    say(c, x0 - 0.10, 0.54, "carbon fibre", pos="left")
    c.circle((x0 + 6.5 * k, 0.54), 0.035, fill="ink", color=None)
