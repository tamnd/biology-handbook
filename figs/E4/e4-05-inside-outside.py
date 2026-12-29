"""E4, Chapter 5, fig:e4-05-inside-outside. (a) The idea of the test, a drawing. (b) The highest amounts of hopanes and steranes in
rocks of 2,700 million years from the Pilbara, Western Australia, from the text of french2015: outsides of older cores 389.5 and
1,039 picograms for each gram of rock, insides of the clean cores below 37.9 and below 32.9."""

import math

import numpy as np

from _e4_05 import FAT, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75


@figure("e4-05-inside-outside", size=(W, H), aspect="equal",
        alt="Panel a: a drill core seen on its cut end; dots lie thick at the rim and thin out inwards. Panel b: bars in picograms for "
            "each gram. Outside of older cores: hopanes 390, steranes 1,039. Inside of clean cores: hopanes below 38, steranes below 33.")
def inside_outside(c):
    c.view(0, W, 0, H)
    c.text((0.05, 2.62), r"\textbf{(a)}", pos="right")
    x, y, rx, ry, h = 0.98, 1.72, 0.72, 0.42, 0.72
    side = [(x + rx * math.cos(t), y + ry * math.sin(t)) for t in np.linspace(math.pi, 2 * math.pi, 40)]
    c.polygon(side + [(px, py - h) for px, py in side[::-1]], fill=tint("muted", 0.55), color="muted", width=1.0)
    ring = [(x + rx * math.cos(t), y + ry * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 80)]
    c.polygon(ring, fill=tint("muted", 0.88), color="muted", width=1.0)
    rng = np.random.default_rng(5)
    dots = []
    while len(dots) < 210:
        t, q = rng.uniform(0, 2 * math.pi), rng.uniform(0, 1)
        depth = rng.exponential(0.13)
        if depth < 0.75:
            f = 0.975 - depth
            dots.append((x + rx * f * math.cos(t), y + ry * f * math.sin(t)))
    while len(dots) < 330:
        t, q = rng.uniform(math.pi, 2 * math.pi), rng.uniform(0.03, 0.97)
        dots.append((x + rx * 0.98 * math.cos(t), y + ry * 0.98 * math.sin(t) - h * q))
    for p in dots:
        c.circle(p, 0.014, color=FAT, width=0.2, fill=FAT)
    c.text((x, 0.36), "dirt: thick at the rim,", pos="center")
    c.text((x, 0.18), "thin in the middle", pos="center")
    c.text((2.10, 2.62), r"\textbf{(b)}", pos="right")
    x0, k = 3.10, 1.62 / 1100
    c.text((2.42, 2.62), "the outsides of older cores", pos="right")
    c.text((2.42, 1.62), "the insides of clean cores", pos="right")
    rows = ((2.36, "hopanes", 389.5, "390", False), (2.08, "steranes", 1039, "1,039", True),
            (1.36, "hopanes", 37.9, "less than 38", False), (1.08, "steranes", 32.9, "less than 33", True))
    for yy, name, v, s, own in rows:
        c.text((x0 - 0.06, yy), name, pos="left")
        c.polygon([(x0, yy - 0.08), (x0 + k * v, yy - 0.08), (x0 + k * v, yy + 0.08), (x0, yy + 0.08)],
                  fill=tint(FAT, 0.15 if own else 0.60), color=FAT, width=0.7)
        c.text((x0 + k * v + 0.05, yy), s, pos="right")
    c.segment((x0, 0.78), (x0 + 1100 * k, 0.78), color="ink", width=0.8)
    c.segment((x0, 0.78), (x0, 1.50), color="ink", width=0.8)
    c.segment((x0, 1.94), (x0, 2.50), color="ink", width=0.8)
    for t in (0, 500, 1000):
        c.segment((x0 + k * t, 0.78), (x0 + k * t, 0.73), color="ink", width=0.8)
        c.text((x0 + k * t, 0.62), f"{t:,}", pos="center")
    c.text((3.72, 0.36), "picograms of fat", pos="center")
    c.text((3.72, 0.18), "in one gram of rock", pos="center")
