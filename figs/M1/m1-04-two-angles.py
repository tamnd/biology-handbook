"""M1, Chapter 4, fig:m1-04-two-angles (section 2). Two plates with two hinges between them, and the view along one hinge."""

import math

import numpy as np

from _m1_04 import GREY, PLATE, SIDE, View, build, head, inch, lead, say, spin, frame
from bhb.figlib import figure

W, H = 5.29, 2.75


def loop(c, p, d, r=0.13, color="accent"):
    """A round arrow about the bond at p with the direction d on the page (an ellipse seen from the side)."""
    d = d / np.linalg.norm(d)
    m = np.array([-d[1], d[0]])
    t = np.radians(np.linspace(-150, 130, 40))
    c.path([p + r * np.sin(a) * m + 0.35 * r * np.cos(a) * d for a in t], color=color, width=1.3, arrow="->")


def look(c, at, phi, r=0.44):
    """The view along the bond from N to the alpha carbon: a clockwise turn is positive. In front the carbon of the plate
    before, at the top. Behind it the three groups of the alpha carbon."""
    at = np.asarray(at, float)

    def way(deg, q=1.0):
        t = math.radians(90 - deg)
        return at + q * r * np.array([math.cos(t), math.sin(t)])

    ring = 0.20
    for deg, word, col in ((phi, "C", "ink"), (phi - 120, "R", GREY), (phi + 120, "H", GREY)):
        p = way(deg)
        c.path([at + (p - at) * ring / r, at + (p - at) * 0.80], color=col, width=1.8)
        if word == "R":
            c.circle(way(deg, 1.05), 0.115, fill=SIDE, color=GREY, width=0.9)
        c.label(way(deg, 1.05), rf"\\mathrm{{{word}}}".replace("\\\\", "\\"), pos="center")
    c.circle(at, ring, fill="white", color="ink", width=1.2)
    c.path([at, way(0, 0.80)], color="ink", width=2.4)
    c.circle(at, 0.05, fill="ink", color="ink")
    c.label(way(0, 1.05), r"\mathrm{C}", pos="center")
    a0, a1 = sorted((90, 90 - phi))
    c.arc(at, 0.12, a0, a1, color="accent", width=1.6)


@figure("m1-04-two-angles", size=(W, H), alt="Left: a piece of a chain with two grey plates that meet at one alpha carbon. One round arrow turns about the bond from "
        "nitrogen to the alpha carbon and is marked phi. The other turns about the bond from the alpha carbon to the next carbon and is marked psi. A side chain, a grey "
        "ball, stands on the alpha carbon. Right: two views along the bond from nitrogen to the alpha carbon. At phi minus 60 the side chain R is opposite to the carbon of "
        "the plate before. At phi plus 60 the side chain R and the next carbon both stand close to that carbon.")
def two(c):
    inch(c)
    c.view(0, W, 0, H)
    ch = build([(-120, 130), (-100, 118), (-120, 130)])
    r = ch[2]
    rot = frame(ch[3]["CA"] - ch[1]["CA"], r["CB"] - r["CA"])
    rot = spin(rot, 0, -22)
    v = View(c, rot, r["CA"], (1.62, 1.38), 0.42)
    for i in (1, 2):
        a, b = ch[i], ch[i + 1]
        q = [v(a["CA"]), v(a["O"]), v(b["CA"]), v(b["H"])]
        m = np.mean(q, axis=0)
        c.path([m + 1.05 * (p - m) for p in q], closed=True, fill=PLATE, color=GREY, width=0.7)
    for i, p, q in ((1, "CA", "C"), (1, "C", "O"), (2, "N", "H"), (2, "N", "CA"), (2, "CA", "C"), (2, "C", "O"), (2, "CA", "CB"), (3, "N", "H"), (3, "N", "CA")):
        c.segment(v(ch[i][p]), v(ch[i][q]), color=GREY if q == "CB" else "ink", width=1.4 if q == "H" else 2.0)
    for i in (1, 2):
        c.segment(v(ch[i]["C"]), v(ch[i + 1]["N"]), width=2.0)
    for i, k in ((2, "N"), (3, "N")):
        c.circle(v(ch[i][k]), 0.095, fill="ink", color="ink")
        c.label(v(ch[i][k]), r"\mathrm{N}", pos="center", color="white")
    for i, k in ((1, "O"), (2, "O")):
        c.circle(v(ch[i][k]), 0.10, fill="white", color="ink", width=0.9)
        c.label(v(ch[i][k]), r"\mathrm{O}", pos="center")
    c.circle(v(r["CB"]), 0.115, fill=SIDE, color=GREY, width=0.9)
    c.label(v(r["CB"]), r"\mathrm{R}", pos="center")
    for i in (1, 2, 3):
        c.circle(v(ch[i]["CA"]), 0.11, fill="white", color="ink", width=0.9)
        c.label(v(ch[i]["CA"]), r"\mathrm{C}_{\alpha}", pos="center")
    n, ca, cc = v(r["N"]), v(r["CA"]), v(r["C"])
    loop(c, (n + ca) / 2, ca - n)
    loop(c, (cc + ca) / 2, cc - ca)
    c.label((n + ca) / 2 + [0.0, -0.17], r"\phi", pos="below", color="accent", gap=1)
    c.label((cc + ca) / 2 + [-0.13, -0.24], r"\psi", pos="below", color="accent", gap=1)
    head(c, 1.62, H - 0.14, "Two hinges")
    head(c, 4.33, H - 0.14, "Along the first hinge")
    look(c, (3.82, 1.52), -60)
    look(c, (4.85, 1.52), 60)
    c.label((3.82, 0.62), r"\phi = -60", pos="center", color="accent")
    c.label((4.85, 0.62), r"\phi = +60", pos="center", color="accent")
    say(c, 3.82, 0.36, "room")
    say(c, 4.85, 0.36, "crowded")
    _ = lead
