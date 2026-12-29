"""B1, Chapter 15, fig:b1-15-targets (section 2). Six targets of antibiotics on one cell of E. coli, cut open."""

import math

import numpy as np

from _b1_15 import FAINT, GREY, SHADE, head, rod, say, scatter, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
X, Y, LONG, WIDE = W / 2, 1.36, 3.90, 1.30


def badge(c, p, n):
    c.circle(p, 0.105, fill="accent", color="white", width=0.8)
    c.text(p, r"\textbf{" + n + "}", color="white")


@figure("b1-15-targets", size=(W, H), aspect="equal",
        alt="A rod-shaped bacterium cut open, with its outer membrane, thin wall and inner membrane drawn as three outlines, the wall as a dashed one. Inside lie a loop of DNA in the middle and many "
            "small ribosomes. Six numbered marks with labels stand round it: 1 the wall, with penicillin; 2 the membrane, with polymyxins; 3 the ribosome, with "
            "tetracycline; 4 the enzyme that untwists DNA, with quinolones; 5 the enzyme that copies DNA into RNA, with rifampicin; 6 the making of folate, with sulfonamides.")
def targets(c):
    c.view(0, W, 0, H)
    c.polygon(rod(X, Y, LONG, WIDE), fill="white", color=GREY, width=1.6)
    c.polygon(rod(X, Y, LONG - 0.14, WIDE - 0.14), color="accent", width=2.0, dash="dashed")
    c.polygon(rod(X, Y, LONG - 0.30, WIDE - 0.30), fill=FAINT, color=GREY, width=1.6)
    t = np.linspace(0, 2 * math.pi, 260)
    k = 1 + 0.20 * np.sin(11 * t)
    c.spline(np.stack([X + 0.05 + 0.72 * k * np.cos(t), Y + 0.23 * k * np.sin(t) + 0.03 * np.sin(5 * t)], axis=1), color="ink", width=1.2, closed=True)

    def free(x, y):
        dx = max(0.0, abs(x - X) - (LONG - WIDE) / 2)
        return math.hypot(dx, y - Y) < (WIDE - 0.30) / 2 - 0.07 and (((x - X - 0.05) / 1.02) ** 2 + ((y - Y) / 0.38) ** 2 > 1)

    for p in scatter(44, free, 0.13, 7, (X - LONG / 2, X + LONG / 2, Y - WIDE / 2, Y + WIDE / 2)):
        c.circle(p, 0.038, fill=tint("ink", 0.55), color=None)
    top, low = Y + WIDE / 2, Y - WIDE / 2
    ends = {"1": (1.05, top - 0.10), "4": (X + 0.22, Y + 0.19), "2": (4.10, top - 0.15), "3": (1.18, Y - 0.30), "5": (X - 0.22, Y - 0.20), "6": (4.02, Y - 0.22)}
    labels = [("1", 0.80, "the wall", "penicillin", True), ("4", X, "DNA, the twist", "quinolones", True), ("2", 4.46, "the membrane", "polymyxins", True),
              ("3", 0.80, "the ribosome", "tetracycline", False), ("5", X, "DNA into RNA", "rifampicin", False), ("6", 4.46, "folate", "sulfonamides", False)]
    c.circle(ends["3"], 0.055, fill=tint("ink", 0.55), color=None)
    c.circle(ends["6"], 0.085, fill=SHADE, color="accent", width=1.0)
    for n, x, name, drug, up in labels:
        y = H - 0.12 if up else 0.32
        head(c, x, y, name)
        say(c, x, y - 0.19, drug)
        e = ends[n]
        start = (e[0] + 0.55 * (x - e[0]), top + 0.16 if up else low - 0.16)
        c.path([start, e], color="ink", width=0.8)
        c.circle(e, 0.028, fill="accent", color=None)
        badge(c, start, n)
