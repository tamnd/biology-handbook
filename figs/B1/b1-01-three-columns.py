"""B1, Chapter 1, fig:b1-01-three-columns (section 5). Three microscopes side by side, each drawn with its source at the top. Not at one scale: an electron microscope is
as tall as a person. The rods at the foot show what each one gives of a cell 2 um long."""

import math

import numpy as np

from _b1_01 import FAINT, GREY, PALE, SHADE, head, lead, oval, rod, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.6
XS = (1.55, 3.02, 4.55)
YS = dict(source=2.98, lens=2.42, thing=1.88, lens2=1.42, picture=0.52)


def coil(c, x, y, gap=0.15):
    """A magnet coil cut open: a box with a cross on each side of the beam."""
    for m in (1, -1):
        u = x + m * (gap + 0.12)
        c.polygon([(u - 0.11, y - 0.10), (u + 0.11, y - 0.10), (u + 0.11, y + 0.10), (u - 0.11, y + 0.10)], fill=GREY, color="ink", width=0.7)
        c.path([(u - 0.07, y - 0.06), (u + 0.07, y + 0.06)], color="white", width=0.8)
        c.path([(u - 0.07, y + 0.06), (u + 0.07, y - 0.06)], color="white", width=0.8)


def gun(c, x, y):
    c.path([(x - 0.09, y + 0.16), (x, y), (x + 0.09, y + 0.16)], color="ink", width=1.4)


def cut_cell(c, x, y):
    c.polygon(rod(x, y, 0.92, 0.42, 12), fill="white", color="ink", width=1.0)
    c.polygon(rod(x, y, 0.84, 0.34, 12), fill=PALE, color="ink", width=0.6)
    rs = np.random.RandomState(3)
    pts = []
    while len(pts) < 90:
        u, v = rs.uniform(-0.38, 0.38), rs.uniform(-0.13, 0.13)
        if abs(u) > 0.27 and math.hypot(abs(u) - 0.27, v) > 0.13 or (u / 0.22) ** 2 + (v / 0.07) ** 2 < 1:
            continue
        pts.append((u, v))
    c.polygon(sh.place(sh.blob(0.21, 0.065, 0.1, rs), (x, y), 12), fill="white", color=None)
    c.stipple(sh.place(pts, (x, y), 12), 0.022, color="ink", layer=2)


def round_cell(c, x, y, g=12):
    for k, (f, t) in enumerate(((1.0, 0.45), (0.80, 0.60), (0.58, 0.75), (0.34, 0.90))):
        up = (1 - f) * 0.10
        c.polygon(rod(x - 0.02 * k, y + up, 0.92 - 0.42 * (1 - f), 0.42 * f, g), fill=tint("ink", t), color="ink" if k == 0 else None, width=0.9)


@figure("b1-01-three-columns", size=(W, H), aspect="equal",
        alt="Three columns side by side, each with a source at the top, a lens, a cell and a picture at the foot. First column, light goes through: a lamp, a glass lens, a cell on "
            "a slide, a second glass lens, and a picture of a rod in one flat colour. Second column, electrons go through: a pointed wire, two magnet coils instead of the "
            "lenses, a thin slice between them, and a picture of a cut cell with two lines round it and dots inside. Third column, electrons scan the surface: a pointed wire, a "
            "coil, a fine beam that moves over a whole cell, a detector at the side, and a picture of a rod that looks round.")
def columns(c):
    c.view(0, W, 0, H)
    for name, y in (("source", YS["source"] + 0.05), ("lens", YS["lens"]), ("cell", YS["thing"]), ("lens", YS["lens2"]), ("picture", YS["picture"])):
        say(c, 0.04, y, name, pos="right")
    for x, (one, two) in zip(XS, (("light", "goes through"), ("electrons", "go through"), ("electrons", "scan the surface")), strict=True):
        head(c, x, H - 0.10, one)
        say(c, x, H - 0.30, two)
    x, y, z = XS
    beam = tint("accent", 0.72)
    # light and transmission: the beam narrows to the specimen and opens again
    for u in (x, y):
        c.polygon([(u, YS["source"]), (u - 0.17, YS["lens"]), (u - 0.05, YS["thing"]), (u - 0.13, YS["lens2"]), (u - 0.42, 0.86), (u + 0.42, 0.86), (u + 0.13, YS["lens2"]), (u + 0.05, YS["thing"]), (u + 0.17, YS["lens"])],
                  fill=beam, color=None)
    c.circle((x, YS["source"] + 0.03), 0.10, fill="white", color="ink", width=1.0)
    for g in range(0, 181, 45):
        d = np.array([math.cos(math.radians(g)), math.sin(math.radians(g))])
        c.path([(x, YS["source"] + 0.03) + 0.13 * d, (x, YS["source"] + 0.03) + 0.17 * d], color="ink", width=0.8)
    for k in ("lens", "lens2"):
        c.polygon(oval(x, YS[k], 0.30, 0.065, n=120), fill=FAINT, color="ink", width=0.9)
        coil(c, y, YS[k])
    gun(c, y, YS["source"])
    gun(c, z, YS["source"])
    c.path([(x - 0.36, YS["thing"] - 0.05), (x + 0.36, YS["thing"] - 0.05)], color="ink", width=1.6)
    c.polygon(rod(x, YS["thing"] + 0.005, 0.20, 0.08), fill="ink", color=None)
    c.path([(y - 0.36, YS["thing"]), (y + 0.36, YS["thing"])], color="ink", width=1.6)
    # scanning
    c.polygon([(z, YS["source"]), (z - 0.13, YS["lens"]), (z + 0.02, YS["thing"] + 0.10), (z + 0.13, YS["lens"])], fill=beam, color=None)
    coil(c, z, YS["lens"])
    c.path([(z - 0.36, YS["thing"] - 0.05), (z + 0.36, YS["thing"] - 0.05)], color="ink", width=1.6)
    c.polygon(rod(z, YS["thing"] + 0.035, 0.30, 0.14), fill="ink", color=None)
    c.arrow((z - 0.10, YS["thing"] + 0.20), (z - 0.32, YS["thing"] + 0.20), color="ink", width=0.9)
    c.arrow((z + 0.06, YS["thing"] + 0.14), (z + 0.42, YS["thing"] + 0.30), color="accent", width=1.2)
    c.polygon(sh.place([(-0.05, -0.11), (0.05, -0.11), (0.05, 0.11), (-0.05, 0.11)], (z + 0.50, YS["thing"] + 0.33), 25), fill=GREY, color="ink", width=0.7)
    c.path([(z + 0.52, YS["thing"] + 0.20), (z + 0.52, 1.02), (z + 0.30, 0.88)], color="ink", width=0.8, dash="dashed")
    say(c, z - 0.10, 1.42, "detector")
    lead(c, (z + 0.22, 1.46), (z + 0.47, YS["thing"] + 0.20))
    # pictures
    for u in XS:
        c.rounded_rect(u - 0.60, 0.20, u + 0.60, 0.86, 0.04, fill="white", color="ink", width=0.8)
    c.polygon(rod(x, 0.53, 0.92, 0.42, 12), fill="accent", color=None)
    cut_cell(c, y, 0.53)
    round_cell(c, z, 0.53)
    for u, words in zip(XS, ("outline", "inside", "outside"), strict=True):
        say(c, u, 0.07, words)
