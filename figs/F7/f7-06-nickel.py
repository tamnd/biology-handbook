"""F7, Chapter 6, fig:f7-06-nickel. A nickel ion held by an arm of the bead at four places and by two histidine rings of a tail, and the ring with a free pair and with a proton."""

import math

import numpy as np
from _f7_06 import CODE, GREEN, PALE, Mol, inch, lines, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.3


def ring(c, x, y, turn, mirror=False, b=0.2):
    """The ring of histidine. The nitrogen with the pair stands at (x, y); the ring lies in the direction `turn`. Returns the place where the chain is bound."""
    r = b / (2 * math.sin(math.pi / 5))
    s = -1 if mirror else 1
    a = math.radians(turn)
    mid = np.array([x + r * math.cos(a), y + r * math.sin(a)])
    # around the ring from the nitrogen: N, C, N-H, C(chain), C, or mirrored
    at = [mid + r * np.array([math.cos(a + math.pi + s * k * 2 * math.pi / 5), math.sin(a + math.pi + s * k * 2 * math.pi / 5)]) for k in range(5)]
    n1, c2, n3, c4, c5 = [(p - np.array([x, y])) / b for p in at]
    spec = f"N1:N {n1[0]:.3f},{n1[1]:.3f}; C2 {c2[0]:.3f},{c2[1]:.3f}; N3:N {n3[0]:.3f},{n3[1]:.3f}; C4 {c4[0]:.3f},{c4[1]:.3f}; C5 {c5[0]:.3f},{c5[1]:.3f}"
    Mol(c, (x, y), spec, rings="N1=C2 C2-N3 N3-C4 C4=C5 C5-N1", b=b)
    out = (at[2] - mid) / r
    h = at[2] + 0.2 * out
    c.segment(tuple(at[2] + 0.075 * out), tuple(h - 0.065 * out), width=0.9)
    c.label(tuple(h), r"\mathrm{H}", pos="center")
    return at[3], (at[3] - mid) / r


@figure(
    "f7-06-nickel",
    size=(W, H),
    alt=(
        "Panel a: a bead at the left carries an arm that ends in a cup. The cup holds a round nickel ion with four lines. On the other side two five sided rings, each with two nitrogen atoms, touch the nickel with one nitrogen. "
        "The rings hang on a chain with six side chains that ends in a green protein. Panel b: above, the ring with two dots, the free pair of electrons, on one nitrogen, and the word holds. Below, the same ring with a proton on that nitrogen and a plus sign, and the words lets go."
    ))
def nickel(c):
    inch(c, W, H)
    say(c, 0.0, 3.13, "(a)", pos="right")
    say(c, 3.75, 3.13, "(b)", pos="right")
    # bead
    t = np.radians(np.linspace(-46, 46, 40))
    r, mx, my = 1.1, -0.75, 1.62
    arc = [(mx + r * math.cos(a), my + r * math.sin(a)) for a in t]
    c.polygon([(0.0, arc[0][1]), *arc, (0.0, arc[-1][1])], fill=PALE, color=None, layer=BACK)
    c.path(arc, width=1.1)
    say(c, 0.02, 0.55, "bead", pos="right")
    ni = np.array([1.42, 1.62])
    # the cup of the arm: four atoms that hold the ion
    cup = [(-0.16, 0.36), (-0.4, 0.13), (-0.4, -0.13), (-0.16, -0.36)]
    pts = [ni + np.array(p) for p in cup]
    back = [ni + np.array(p) for p in ((-0.3, 0.52), (-0.62, 0.26), (-0.72, 0), (-0.62, -0.26), (-0.3, -0.52))]
    c.spline([tuple(pts[0]), *[tuple(p) for p in back], tuple(pts[3])], width=2.2, color="ink")
    c.segment((0.35, 1.62), tuple(back[2]), width=2.2)
    for p, q in ((pts[1], (-0.62, 0.26)), (pts[2], (-0.62, -0.26))):
        c.segment(tuple(p), tuple(ni + np.array(q)), width=2.2)
    for p in pts:
        d = (ni - p) / np.linalg.norm(ni - p)
        c.path([tuple(p), tuple(ni - 0.17 * d)], width=1.0, dash="dashed")
        c.circle(tuple(p), 0.045, fill="ink", color="ink")
    c.circle(tuple(ni), 0.165, fill=tint("series1", 0.75), color="series1", width=1.1)
    c.label(tuple(ni), r"\mathrm{Ni}^{2+}", pos="center")
    say(c, 0.95, 2.4, "four grips")
    # two rings of the tail
    ends = []
    for turn, mirror in ((38, False), (-38, True)):
        d = np.array([math.cos(math.radians(turn)), math.sin(math.radians(turn))])
        q = ni + 0.42 * d
        c.path([tuple(ni + 0.17 * d), tuple(q - 0.07 * d)], width=1.0, dash="dashed")
        ends.append(ring(c, *q, turn, mirror=mirror))
    # the chain, with six places
    y = np.linspace(2.62, 0.9, 6)
    chain = [(2.88 + 0.07 * (-1) ** k, v) for k, v in enumerate(y)]
    c.path(chain, width=1.6, color=GREEN)
    for k, p in enumerate(chain):
        c.circle(p, 0.05, fill="white", color=GREEN, width=1.0)
        if k == 1:
            c.path([tuple(ends[0][0]), p], width=0.9)
        elif k == 4:
            c.path([tuple(ends[1][0]), p], width=0.9)
        else:
            c.segment((p[0] + 0.05, p[1]), (p[0] + 0.17, p[1]), width=0.9)
            pent = [(p[0] + 0.27 + 0.1 * math.cos(math.pi + a * 2 * math.pi / 5), p[1] + 0.1 * math.sin(math.pi + a * 2 * math.pi / 5)) for a in range(5)]
            c.path(pent, closed=True, width=0.9)
    c.path([chain[-1], (2.88, 0.72)], width=1.6, color=GREEN)
    c.rounded_rect(2.68, 0.1, 3.08, 0.72, 0.1, fill=tint(GREEN, 0.45), color=GREEN, width=1.1)
    for v in (0.22, 0.38, 0.54):
        c.segment((2.69, v - 0.05), (3.07, v + 0.07), color=GREEN, width=0.6)
    say(c, 2.6, 0.38, "protein", pos="left")
    say(c, 2.88, 2.88, "six histidines")
    # b: the ring with a free pair, and with a proton
    for yy, proton, words in ((2.42, False, "pH 8: holds"), (0.98, True, "pH 5: lets go")):
        x = 4.36
        p, u = ring(c, x, yy, 0)
        c.segment(tuple(p), tuple(p + 0.2 * u), width=0.9)
        if proton:
            c.segment((x - 0.075, yy), (x - 0.19, yy), width=0.9, color="series2")
            c.label((x - 0.255, yy), r"\mathrm{H}", pos="center", color="series2")
            c.label((x + 0.17, yy), "+", pos="center", color="series2")
        else:
            for s in (-0.035, 0.035):
                c.circle((x - 0.11, yy + s), 0.018, fill="series2", color="series2")
        say(c, 4.52, yy - 0.62, words)
