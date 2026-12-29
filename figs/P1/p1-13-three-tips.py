"""P1, Chapter 13, fig:p1-13-three-tips (03-auxin-the-substance-that-moves.md). Boysen Jensen, Paal and Went. Drawn after the text of Went and Thimann 1937, not to scale."""

import numpy as np

from _p1_13 import SOFT, STEM, Tissue, bent, dots, lead, light, say, sheath, w
from bhb.figlib import figure, tint

W, H = w(1), 2.85
VW, VH = 1.72, 2.38
D = 0.20
JELLY = tint("water", 0.72)


def stump(c, x, y, low, arc, deg):
    p = bent(x, y, low, arc, deg, 0.05)
    t = Tissue(p, D, tip=0)
    c.polygon(t.edge(), fill=SOFT, color="ink", width=0.9)
    return p, t


def cap(c, p, deg, shift=0.0, gap=0.0, long=0.42):
    """A cut tip on the end of a stump, moved to the right by `shift`."""
    a = np.radians(90 + deg)
    d = np.array([np.cos(a), np.sin(a)])
    o = np.array([d[1], -d[0]])
    q = p[-1] + o * shift + d * gap
    sheath(c, bent(q[0], q[1], long, 0, 0, start=90 + deg), D, fill=STEM)
    return q, d, o


@figure("p1-13-three-tips", size=(W, H), aspect="equal", panels=3, cols=3,
        alt="Three panels with grass shoots. Panel a, Boysen Jensen: a tip sits on a layer of gelatin on its stump, light comes from the left, and the shoot leans to the left. "
            "Beside it a shoot with a plate of mica half way in on the right, shaded side stands straight. Panel b, Paál: in the dark a cut tip sits on the right half of a "
            "stump, and the shoot leans to the left. Panel c, Went: cut tips stand on a slab of agar, and beside it an agar cube sits on the right half of a stump, which "
            "leans to the left.")
def three_tips(a, b, d):
    for c in (a, b, d):
        c.view(0, VW, 0, VH)
    light(a, 0.0, 0.22, 1.98, 1.30, 0.94)
    p, t = stump(a, 0.72, 0.40, 0.28, 0.55, 30)
    q, e, o = cap(a, p, 30, gap=0.07)
    a.polygon([p[-1] - o * D / 2, p[-1] + o * D / 2, q + o * D / 2, q - o * D / 2], fill=JELLY, color="ink", width=0.8)
    say(a, 0.50, 0.17, "gelatin")
    lead(a, (0.44, 0.30), p[-1] - o * 0.06 + e * 0.03)
    sheath(a, bent(1.34, 0.40, 1.32, 0, 0), D)
    a.polygon([(1.34, 1.26), (1.60, 1.26), (1.60, 1.30), (1.34, 1.30)], fill="ink", color="ink", width=0.6)
    say(a, 1.40, 0.17, "mica")
    lead(a, (1.54, 0.30), (1.56, 1.24))
    a.caption = "Boysen Jensen"
    b.rounded_rect(0.10, 0.02, VW - 0.10, VH - 0.06, 0.06, fill=tint("ink", 0.72), color=None)
    p, t = stump(b, 1.08, 0.40, 0.28, 0.62, 34)
    cap(b, p, 34, shift=0.09)
    say(b, 0.86, 0.19, "in the dark")
    b.caption = "Paál"
    d.polygon([(0.05, 0.40), (0.72, 0.40), (0.72, 0.53), (0.05, 0.53)], fill=JELLY, color="ink", width=0.8)
    for x in (0.17, 0.385, 0.60):
        sheath(d, bent(x, 0.53, 0.36, 0, 0), 0.15, fill=STEM)
        dots(d, [(x - 0.03, 0.46), (x + 0.05, 0.49)], 0.018)
    d.arrow((0.46, 1.04), (0.74, 1.30), color="ink", width=1.2)
    p, t = stump(d, 1.44, 0.40, 0.28, 0.62, 34)
    q = t.at(1.0, 0.45)
    r = np.radians(124)
    e = np.array([np.cos(r), np.sin(r)])
    o = np.array([e[1], -e[0]])
    s = 0.17
    d.polygon([q - o * s * 0.35, q + o * s * 0.65, q + o * s * 0.65 + e * s, q - o * s * 0.35 + e * s], fill=JELLY, color="ink", width=0.8)
    dots(d, [q + e * 0.05, q + e * 0.11 + o * 0.05, q + e * 0.12 - o * 0.02], 0.018)
    say(d, 0.40, 0.17, "agar")
    say(d, 1.36, 1.72, "a cube")
    lead(d, (1.34, 1.60), q + e * 0.17 + o * 0.03)
    d.caption = "Went"
