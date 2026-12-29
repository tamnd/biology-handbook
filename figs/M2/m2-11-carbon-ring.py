"""M2, Chapter 11, fig:m2-11-carbon-ring. The books of carbon: an animal's ring, and the short cut of a seed."""

import numpy as np
from _m2_11 import carbon, inch, lines
from bhb.figlib import figure

R = 0.78


def pair(c, x, y):
    c.segment((x, y), (x + 0.15, y), width=1.0, layer=3)
    for k in range(2):
        carbon(c, (x + 0.15 * k, y), "", True, 0.055)


def arc(c, x, y, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 40))
    c.path(np.stack([x + R * np.cos(t), y + R * np.sin(t)], axis=1), arrow="->", **kw)


def node(c, x, y, a, n, name, side):
    p = (x + R * np.cos(np.radians(a)), y + R * np.sin(np.radians(a)))
    c.circle(p, 0.13, n=36, fill="white", color="ink", width=1.1, layer=5)
    c.text(p, r"\textbf{" + str(n) + "}")
    if name:
        c.text((p[0] + {"left": -0.17, "right": 0.17}.get(side, 0), p[1] + {"above": 0.23, "below": -0.23}.get(side, 0)), name,
               pos=side if side in ("left", "right") else "center")
    return p


@figure(
    "m2-11-carbon-ring",
    size=(5.35, 3.1),
    alt=(
        "Two rings that turn clockwise, with the number of carbon atoms at each stop. Panel a, an animal: two coloured carbons join 4 and make"
        " 6. One carbon dioxide leaves and 5 are left, a second leaves and 4 are left, and these close the ring. In 2, out 2, left over 0."
        " Panel b, a seed: 6 is cut into 4 and 2. A second pair of coloured carbons joins the 2 and makes 4. The ring closes with one 4,"
        " and another 4 is left over for sugar. In 4, out 0, left over 4."
    ))
def rings(c):
    inch(c)
    # an animal
    x, y = 0.95, 0.0
    a = [100, 10, -80, -170]
    for u, v in ((100, 10), (10, -80), (-80, -170), (-170, -260)):
        arc(c, x, y, u - 11, v + 13, width=1.5)
    node(c, x, y, a[0], 4, "", "above")
    node(c, x, y, a[1], 6, "", "right")
    node(c, x, y, a[2], 5, "", "below")
    node(c, x, y, a[3], 4, "", "left")
    pair(c, x + 0.62, y + 1.0)
    c.arrow((x + 0.66, y + 0.93), (x + 0.6, y + 0.62), width=1.2)
    for b in (-38, -128):
        q = np.array([np.cos(np.radians(b)), np.sin(np.radians(b))])
        c.arrow(tuple(np.array([x, y]) + 0.82 * q), tuple(np.array([x, y]) + 1.07 * q), width=1.2)
        c.label(tuple(np.array([x, y]) + 1.1 * q), r"\mathrm{CO_2}", pos="right" if b == -38 else "left")
    lines(c, (x, y), "in 2, out 2|left over 0")
    c.text((x, y - 1.45), "(a)~an animal")
    # a seed: the ring with the short cut
    x = 3.72
    for u, v in ((100, 10), (-170, -260)):
        arc(c, x, y, u - 11, v + 13, width=1.5)
    p6 = node(c, x, y, 10, 6, "", "right")
    p2 = (x + 0.3, y - 0.72)
    p4 = node(c, x, y, -170, 4, "", "left")
    node(c, x, y, 100, 4, "", "above")
    c.path([(p6[0] - 0.14, p6[1] - 0.03), (p4[0] + 0.15, p4[1] + 0.0)], width=1.5, arrow="->")
    c.path([(p6[0] - 0.05, p6[1] - 0.13), (p2[0] + 0.12, p2[1] + 0.09)], width=1.5, arrow="->")
    c.circle(p2, 0.13, n=36, fill="white", color="ink", width=1.1, layer=5)
    c.text(p2, r"\textbf{2}")
    q4 = (x - 0.55, y - 0.95)
    c.arrow((p2[0] - 0.14, p2[1] - 0.04), (q4[0] + 0.15, q4[1] + 0.03), width=1.5)
    c.circle(q4, 0.13, n=36, fill="white", color="accent", width=1.6, layer=5)
    c.text(q4, r"\textbf{4}")
    c.arrow((q4[0] - 0.14, q4[1]), (q4[0] - 0.42, q4[1]), width=1.5)
    lines(c, (q4[0] - 0.46, q4[1]), "to|sugar", pos="left")
    pair(c, x + 0.62, y + 1.0)
    c.arrow((x + 0.66, y + 0.93), (x + 0.6, y + 0.62), width=1.2)
    pair(c, x + 0.2, y - 1.13)
    c.arrow((x + 0.18, y - 1.06), (x + 0.02, y - 0.86), width=1.2)
    lines(c, (x - 0.02, y + 0.38), "in 4, out 0|left over 4")
    c.text((x, y - 1.45), "(b)~a sunflower seed")
