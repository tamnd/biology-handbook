"""M1, Chapter 4, fig:m1-04-peptide-plane (section 1). Two drawings of one bond, and the flat plate with its lengths."""

import numpy as np

from _m1_04 import PLATE, _in_plate, inch, say
from bhb.figlib import figure

W, H = 5.29, 3.5


def bond(c, p, q, n=1, a=0.085, b=0.085, color="ink", width=1.3):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = (q - p) / np.linalg.norm(q - p)
    m = np.array([-d[1], d[0]]) * 0.026
    p, q = p + a * d, q - b * d
    for k in ((0,) if n == 1 else (-1, 1)):
        c.segment(p + k * m, q + k * m, color=color, width=width)


def pair(c, p, deg):
    """A lone pair: two dots on the side `deg` of the atom at p."""
    t = np.radians(deg)
    o = np.asarray(p, float) + 0.115 * np.array([np.cos(t), np.sin(t)])
    m = 0.032 * np.array([-np.sin(t), np.cos(t)])
    for k in (-1, 1):
        c.circle(o + k * m, 0.0125, fill="ink", color=None)


def form(c, at, s, charged):
    """One of the two forms. The atoms have their true angles."""
    a = {k: np.asarray(at) + s * r for k, r in ATOMS.items()}
    bond(c, a["CA"], a["C"], a=0, b=0)
    bond(c, a["C"], a["O"], 1 if charged else 2, a=0.0)
    bond(c, a["C"], a["N"], 2 if charged else 1, a=0.0)
    bond(c, a["N"], a["H"])
    bond(c, a["N"], a["CA2"], b=0)
    c.label(a["O"], r"\mathrm{O}", pos="center")
    c.label(a["N"], r"\mathrm{N}", pos="center")
    c.label(a["H"], r"\mathrm{H}", pos="center")
    if charged:
        for d in (190, 100, 10):
            pair(c, a["O"], d)
        c.label(a["O"] + [0.17, 0.12], "-", pos="center")
        c.label(a["N"] + [0.14, 0.10], "+", pos="center")
    else:
        for d in (160, 40):
            pair(c, a["O"], d)
        pair(c, a["N"], 78)
    return a


def flat():
    """The unit without the slope of the helix strip."""
    from _m1_04 import CHORD, RISE, SLOPE
    r = np.array([[np.cos(SLOPE), np.sin(SLOPE)], [-np.sin(SLOPE), np.cos(SLOPE)]])
    a = {k: r @ np.asarray(p) for k, p in _in_plate().items()}
    a["CA2"] = r @ np.array([CHORD, RISE])
    return a


ATOMS = flat()


@figure("m1-04-peptide-plane", size=(W, H), alt="Above, two drawings of the same group of six atoms with a double-headed arrow between them. In the left drawing carbon and "
        "oxygen share two pairs of electrons and nitrogen has one pair of its own. In the right drawing carbon and nitrogen share two pairs, oxygen has three pairs and "
        "a minus sign, and nitrogen has a plus sign. Below left, a grey plate that holds all six atoms, with the lengths 0.146, 0.133, 0.152 and 0.123 nanometres and the "
        "distance 0.38 nanometres between the two alpha carbons on opposite sides. Below right, the cis plate, where both alpha carbons are on the same side.")
def plane(c):
    inch(c)
    c.view(0, W, 0, H)
    form(c, (0.62, 2.75), 0.31, False)
    form(c, (3.12, 2.75), 0.31, True)
    c.arrow((2.15, 2.77), (2.75, 2.77), both=True, width=1.1)
    # the plate, trans
    s, at = 0.52, np.array([0.55, 1.06])
    a = {k: at + s * p for k, p in ATOMS.items()}
    slab(c, a)
    draw(c, a)
    mid = lambda p, r: (a[p] + a[r]) / 2  # noqa: E731
    c.text(mid("CA", "C") + [-0.02, 0.05], "0.152", pos="above left", gap=1)
    c.text(mid("C", "O") + [0.05, 0.0], "0.123", pos="right", gap=1)
    c.text((1.32, a["CA"][1]), "0.133", pos="below", gap=3, color="accent")
    c.text(mid("N", "CA2") + [0.0, -0.05], "0.146", pos="below right", gap=1)
    c.helper(a["CA"] + [0.13, 0], a["CA2"] - [0.13, 0])
    c.text((2.02, a["CA"][1]), "0.38", pos="above", gap=1.5)
    say(c, 1.55, 0.10, "trans: lengths in nm")
    # cis: the same atoms, the second half turned over about C-N
    b = {k: np.array(p) for k, p in ATOMS.items()}
    d = (b["N"] - b["C"]) / np.linalg.norm(b["N"] - b["C"])
    for k in ("H", "CA2"):
        r = b[k] - b["N"]
        b[k] = b["N"] + 2 * (r @ d) * d - r
    t = np.radians(47)
    r = np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])
    b = {k: r @ p for k, p in b.items()}
    lo, hi = np.min(list(b.values()), axis=0), np.max(list(b.values()), axis=0)
    b = {k: np.array([4.22, 1.08]) + s * (p - (lo + hi) / 2) for k, p in b.items()}
    slab(c, b)
    draw(c, b)
    u = (b["CA2"] - b["CA"]) / np.linalg.norm(b["CA2"] - b["CA"])
    c.helper(b["CA"] + 0.13 * u, b["CA2"] - 0.13 * u)
    c.text((b["CA"] + b["CA2"]) / 2 + [0.0, 0.0], "0.30", pos="above", gap=1.5)
    say(c, 4.22, 0.10, "cis: the rare form")


def slab(c, a):
    q = np.array(list(a.values()))
    (x0, y0), (x1, y1) = q.min(axis=0) - 0.15, q.max(axis=0) + 0.13
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=PLATE, color=None)


def draw(c, a):
    for p, q, col, w in (("CA", "C", "ink", 2.0), ("N", "CA2", "ink", 2.0), ("C", "O", "ink", 2.0), ("N", "H", "ink", 1.5), ("C", "N", "accent", 2.6)):
        c.segment(a[p], a[q], color=col, width=w)
    for k, r in (("CA", 0.115), ("CA2", 0.115), ("O", 0.10), ("H", 0.085)):
        c.circle(a[k], r, fill="white", color="ink", width=0.9)
    c.circle(a["N"], 0.10, fill="ink", color="ink", width=0.9)
    c.label(a["N"], r"\mathrm{N}", pos="center", color="white")
    c.label(a["O"], r"\mathrm{O}", pos="center")
    c.label(a["H"], r"\mathrm{H}", pos="center")
    for k in ("CA", "CA2"):
        c.label(a[k], r"\mathrm{C}_{\alpha}", pos="center")
