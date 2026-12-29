"""M1, Chapter 15, fig:m1-15-atcase-parts. Aspartate transcarbamoylase from the side, in the tense form (6AT1) and in
the relaxed form (1D09). Each entry holds a third of the enzyme; the crystal gives the other two thirds by turns of 120
degrees around its axis. An active site of 6AT1 is the place of the ligand of 1D09 after the large chains are laid on
each other."""

import math

import numpy as np
from _m1_15 import ENZ, PRO, SUB, A, by_number, fit, load, outline
from bhb.figlib import BACK, MARK, figure, tint

AXES = {"6AT1": (122.0, 61.0, 105.6551), "1D09": (122.24, 61.12, 105.86295)}  # shifts of the turns, in angstrom
VIEW = math.radians(30)  # so that the gap between the rings faces you


def thirds(entry, p):
    """The points p in the three thirds of the whole enzyme."""
    p = np.asarray(p, float)
    a, b, d = AXES[entry]
    s = math.sqrt(3) / 2
    one = np.array([[-0.5, -s, 0], [s, -0.5, 0], [0, 0, 1]])
    return [p, p @ one.T + [a, 0, 0], p @ one + [b, d, 0]]


def side(p, middle):
    """The page seen from the side: x to the right, the axis upright, and the third number towards you."""
    q = np.asarray(p, float) - middle
    c, s = math.cos(VIEW), math.sin(VIEW)
    return np.stack([c * q[..., 0] + s * q[..., 1], q[..., 2], s * q[..., 0] - c * q[..., 1]], axis=-1)


def enzyme(c, entry, sites, places):
    _, chains = load(entry)
    whole = [(ch["name"], p) for ch in chains for p in thirds(entry, ch["ca"])]
    middle = np.concatenate([p for _, p in whole]).mean(axis=0)
    whole = sorted(((n, side(p, middle)) for n, p in whole), key=lambda t: t[1][:, 2].mean())
    for i, (name, p) in enumerate(whole):
        color = ENZ if name in "AC" else PRO
        near = i / (len(whole) - 1)
        c.shapes([(g * A).tolist() for g in outline(p)], color=color, width=0.8, fill=tint(color, 0.72 - 0.3 * near),
                 layer=BACK, spline=True, closed=True)
    for pts, color in ((sites, SUB), (places, "series5")):
        for p in (side(q, middle) for q in pts):
            if p[2] > 0:
                c.circle(p[:2] * A, 2.4 * A, fill=color, color="white", width=0.7, layer=MARK)
    z = np.concatenate([p for _, p in whole])
    return z[:, 1].min(), z[:, 1].max(), z[:, 0].max()


@figure("m1-15-atcase-parts", size=(5.29, 2.9), panels=2, share=True, ratios=(1, 1),
        alt="Two drawings of one enzyme from the side at one scale. Each has a plum ring above and a plum ring below,"
            " joined by orange chains at the sides. In a, the tense form, the two rings lie close together; the height"
            " is marked 9.6 nanometres. In b, the relaxed form, there is a gap between the rings; the height is marked"
            " 10.8 nanometres. Small blue dots mark active sites in both, and small red dots the places of CTP in a.")
def draw(tense, relaxed):
    atoms, chains = load("1D09")
    big = {ch["name"]: by_number(ch) for ch in chains}
    _, chains6 = load("6AT1")
    small = {ch["name"]: by_number(ch) for ch in chains6}
    centre = {n: atoms[n, k, "C2"] for n, k in (("A", 1311), ("C", 1312))}
    sites6 = []
    for n, p in centre.items():
        both = [i for i in big[n] if i in small[n]]
        r, t = fit([big[n][i] for i in both], [small[n][i] for i in both])
        sites6 += thirds("6AT1", [r @ p + t])
    ctp, _ = load("5AT1")
    places = [q for n in "BD" for q in thirds("6AT1", [ctp[n, 155, "C4'"]])]
    flat = [q for p in centre.values() for q in thirds("1D09", [p])]
    for c, entry, sites, red, name, high in (
        (tense, "6AT1", sites6, places, "tense", "9.6 nm"),
        (relaxed, "1D09", flat, [], "relaxed", "10.8 nm"),
    ):
        low, top, right = enzyme(c, entry, [q[0] for q in sites], [q[0] for q in red])
        x = (right + 9) * A
        c.arrow((x, 0), (x, top * A), color="ink", width=0.8)
        c.arrow((x, 0), (x, low * A), color="ink", width=0.8)
        for y in (low, top):
            c.path([(x - 2.5 * A, y * A), (x + 2.5 * A, y * A)], color="ink", width=0.8)
        c.text((x + 2 * A, 0), high, pos="right")
        c.caption = name
