"""B1, Chapter 12, fig:b1-12-light-vesicles (section 1). The bags of Racker and Stoeckenius: pump and light, pump with enzyme and light, dark."""

import math

import numpy as np

from _b1_12 import CODE, lead, oval, say, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.05
R = 0.52
IN = 0.055      # half the thickness of the membrane


def bag(c, dark=False):
    c.polygon([(-0.86, -0.80), (0.86, -0.80), (0.86, 0.94), (-0.86, 0.94)], fill=tint("ink", 0.80) if dark else "white", color="muted", width=0.8)
    c.circle((0, 0), R + IN, fill=tint("membrane", 0.55), color="ink", width=0.9)
    c.circle((0, 0), R - IN, fill="white", color="ink", width=0.9)


def pump(c, light=True):
    """The purple pump at the top of the bag."""
    for u in (-0.055, 0.0, 0.055):
        c.polygon(oval(u, R, 0.034, 0.105), fill=tint("signal", 0.15), color="ink", width=0.7)
    if light:
        x = np.linspace(0, 1, 60)
        a, b = np.array([0.52, 0.86]), np.array([0.10, R + 0.06])
        d = b - a
        n = np.array([-d[1], d[0]]) / np.hypot(*d)
        c.path([a + d * t + n * 0.032 * math.sin(2 * math.pi * 5 * t) * min(1, max(0, (0.72 - t) * 8)) for t in x], color="energy", width=1.6, arrow="->")
        c.arrow((0.0, R + 0.24), (0.0, R - 0.22), color="water", width=1.4)


def enzyme(c):
    """The mushroom of ATP synthase: the head stands outside, at the lower right."""
    q = lambda p: sh.place(np.asarray(p, float), (0, 0), -48)  # noqa: E731
    c.polygon(q([(R - 0.075, -0.075), (R + 0.075, -0.075), (R + 0.075, 0.075), (R - 0.075, 0.075)]), fill=tint("accent", 0.55), color="ink", width=0.8)
    c.polygon(q([(R + 0.075, -0.022), (R + 0.16, -0.022), (R + 0.16, 0.022), (R + 0.075, 0.022)]), fill=tint("accent", 0.55), color="ink", width=0.8)
    c.polygon(q(sh.blob(0.085, 0.115, 0) + (R + 0.22, 0)), fill=tint("accent", 0.30), color="ink", width=0.8)


@figure("b1-12-light-vesicles", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three round bags side by side. Panel a, pump and light: a purple pump in the membrane, a ray of light on it, protons gather inside, and no ATP is made. "
            "Panel b, pump, enzyme and light: protons go in through the pump and out through a mushroom-shaped enzyme, and ATP is made outside. Panel c, pump and "
            "enzyme in the dark: no protons inside and no ATP.")
def bags(a, b, d):
    for c in (a, b, d):
        c.view(-0.87, 0.87, -0.82, 0.96)
    bag(a)
    pump(a)
    for x, y in ((-0.22, 0.10), (0.24, 0.12), (-0.05, -0.08), (0.24, -0.08), (-0.26, -0.17), (0.04, -0.28)):
        a.text((x, y), r"H$^+$", pos="center", color="water")
    say(a, -0.17, -0.69, "no ATP")
    a.caption = "pump, light"
    bag(b)
    pump(b)
    for x, y in ((-0.20, 0.10), (0.20, 0.13), (-0.10, -0.15)):
        b.text((x, y), r"H$^+$", pos="center", color="water")
    enzyme(b)
    t = math.radians(-48)
    b.arrow((0.16 * math.cos(t), 0.16 * math.sin(t)), (0.42 * math.cos(t), 0.42 * math.sin(t)), color="water", width=1.4)
    b.text((-0.17, -0.69), r"\strut\textbf{ATP}", pos="center", color="accent")
    b.caption = "pump, enzyme, light"
    bag(d, dark=True)
    pump(d, light=False)
    enzyme(d)
    say(d, -0.17, -0.69, "no ATP")
    d.caption = "pump, enzyme, dark"
