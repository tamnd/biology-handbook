"""P1, Chapter 8, fig:p1-08-four-lights (mech:p1-08-four-lights, section 4). Carbon dioxide of one leaf cell at four strengths of light."""

import numpy as np

from _p1_08 import box, chloroplast, gas, mitochondrion, moon, say, sun, w
from bhb.figlib import figure, tint

PANELS = 4
W, H = w(1), 2.80
VW, VH = 1.30, 2.28
SKIES = (tint("ink", 0.15), tint("ink", 0.62), tint("water", 0.80), tint("water", 0.72))
SKY = 1.52                                   # the lower edge of the sky
CELL = (0.10, 0.08, 1.20, 1.12)
CX, CY = 0.62, 0.34                          # the chloroplast
MX, MY = 0.62, 0.86                          # the mitochondrion


def cell(c, sky):
    c.view(0, VW, 0, VH)
    box(c, 0.02, SKY, VW - 0.02, VH - 0.02, fill=sky, color=None)
    x0, y0, x1, y1 = CELL
    c.rounded_rect(x0, y0, x1, y1, 0.14, fill=tint("plastid", 0.90), color="ink", width=1.3)
    chloroplast(c, CX, CY, 0.32)
    mitochondrion(c, MX - 0.12, MY, 0.24)


def inside(c):
    gas(c, (MX - 0.14, MY - 0.12), (MX - 0.14, CY + 0.17))


@figure("p1-08-four-lights", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels, each with a leaf cell that holds one green chloroplast and one mitochondrion, and a sky above it. Panel a, dark with a moon: a thick dashed arrow with "
            "CO2 goes from the mitochondrion out of the cell. Panel b, dawn: one arrow goes from the mitochondrion to the chloroplast, and a thin one goes out. Panel c, "
            "brighter: the only arrow goes from the mitochondrion to the chloroplast. Panel d, noon with a full sun: the arrow from the mitochondrion to the chloroplast, and "
            "two arrows from the air to the chloroplast.")
def lights(a, b, d, e):
    for c, sky in zip((a, b, d, e), SKIES, strict=True):
        cell(c, sky)
    out = ((MX + 0.12, MY + 0.06), (MX + 0.40, 1.46))
    moon(a, 0.32, 1.95, 0.15, SKIES[0])
    gas(a, *out, width=2.4)
    say(a, 0.52, 1.32, r"CO\textsubscript{2}")
    a.caption = "dark"
    sun(b, 0.65, SKY, 0.15, rays=7, lo=0, hi=180)
    box(b, 0.02, 1.16, VW - 0.02, SKY - 0.02, fill="white", color=None)
    gas(b, *out, width=1.0)
    inside(b)
    b.caption = "first light"
    sun(d, 0.65, 1.80, 0.12, rays=10)
    inside(d)
    d.caption = "gain equals loss"
    sun(e, 0.65, 1.92, 0.16, rays=12)
    inside(e)
    for x in (0.74, 0.88):
        gas(e, (x + 0.12, 1.46), (x, CY + 0.17 if x < 0.8 else CY + 0.12))
    e.caption = "noon"
