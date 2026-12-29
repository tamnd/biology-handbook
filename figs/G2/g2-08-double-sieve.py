"""G2, Chapter 8, fig:g2-08-double-sieve. The two sieves of the enzyme for isoleucine."""

import numpy as np
from _g2_08 import AMINO, CODE, POL, RNA, Mol, arcs, head, inch, lead, lines, say, tint, trna  # noqa: F401
from bhb.figlib import BACK, figure

SIDE = {
    "Val": ("C1 0,-0.9; C2 C1 90; C3 C2 30; C4 C2 150", "", 0.17),
    "Ile": ("C1 0,-1.2; C2 C1 90; C3 C2 150; C4 C2 30; C5 C4 90", "", 0.215),
    "Phe": ("C0 0,-1.9; C7 C0 90; C1 C7 90; C2 C1 30; C3 C2 90; C4 C3 150; C5 C4 210; C6 C1 150", "C6-C5 C2=C3 C4=C5 C1=C6", 0.31),
}


def acid(c, x, y, kind, words=True, dy=0.0):
    spec, rings, r = SIDE[kind]
    c.circle((x, y), r, fill=tint(AMINO, 0.72), color=AMINO, width=1.0)
    Mol(c, (x, y), spec, rings=rings, b=0.125, bare=True, width=1.2)
    if words:
        say(c, x, y - r - 0.13 + dy, kind)


def slab(c, x0, x1, y0, y1, hole, wide, deep):
    """A piece of the enzyme with a round pocket that opens at the top."""
    r = wide / 2
    pocket = arcs(hole, y1 - deep + r, r, 180, 360)
    pts = np.vstack([[(x0, y0), (x0, y1), (hole - r, y1)], pocket, [(hole + r, y1), (x1, y1), (x1, y0)]])
    c.polygon(pts, fill=tint(POL, 0.72), color=POL, width=1.1, layer=BACK)


@figure(
    "g2-08-double-sieve",
    size=(5.35, 3.0),
    alt=(
        "Three stages from left to right. Many amino acids of different size arrive. The first pocket takes isoleucine and "
        "the smaller valine and refuses the larger phenylalanine. The second pocket is narrower: valine goes in and is cut "
        "off with water, isoleucine is too large and stays on the tRNA. At the right a tRNA with isoleucine leaves."
    ))
def double_sieve(c):
    inch(c)
    acid(c, 0.35, 2.5, "Phe")
    acid(c, 0.95, 2.62, "Ile")
    acid(c, 0.95, 1.98, "Val")
    # the first sieve
    for x, kind in ((0.45, "Ile"), (1.15, "Val")):
        slab(c, x - 0.35, x + 0.35, 0.42, 1.12, x, 0.46, 0.5)
        acid(c, x, 0.86 if kind == "Ile" else 0.81, kind, words=False)
    head(c, 0.8, 0.22, "first sieve")
    say(c, 0.8, 0.02, "keeps out what is too large")
    c.arrow((0.95, 1.62), (0.95, 1.26), color="ink", width=1.2)
    c.spline([(0.36, 1.92), (0.34, 1.5), (0.22, 1.4), (0.06, 1.75)], color="muted", width=1.2, arrow="->")
    # the second sieve
    c.arrow((1.62, 0.95), (2.02, 0.95), color="ink", width=1.4)
    for x, kind, wide in ((2.5, "Ile", 0.36), (3.3, "Val", 0.36)):
        slab(c, x - 0.35, x + 0.35, 0.42, 1.12, x, wide, 0.46)
        y = 1.32 if kind == "Ile" else 0.85
        acid(c, x, y, kind, words=False)
        r = SIDE[kind][2]
        top = y + r
        c.path([(x, top), (x, 1.72)], color=RNA, width=1.6)
        c.path([(x, 1.7), (x, 1.98), (x + 0.12, 2.1), (x + 0.12, 2.6)], color=RNA, width=7.4)
        c.path([(x, 1.7), (x, 1.98), (x + 0.12, 2.1), (x + 0.12, 2.6)], color=tint(RNA, 0.45), width=5.8)
    head(c, 2.9, 0.22, "second sieve")
    say(c, 2.9, 0.02, "cuts off what is too small")
    c.arrow((3.62, 1.36), (3.36, 1.36), color="#2493B8", width=1.4)
    c.text((3.66, 1.36), r"\strut water", pos="right", gap=0, color="#2493B8")
    say(c, 2.9, 2.74, "tRNA")
    # out
    c.arrow((3.86, 0.95), (4.26, 0.95), color="ink", width=1.4)
    x = 4.85
    acid(c, x, 1.32, "Ile", words=False)
    c.path([(x, 1.53), (x, 1.72)], color=RNA, width=1.6)
    c.path([(x, 1.7), (x, 1.98), (x + 0.12, 2.1), (x + 0.12, 2.6)], color=RNA, width=7.4)
    c.path([(x, 1.7), (x, 1.98), (x + 0.12, 2.1), (x + 0.12, 2.6)], color=tint(RNA, 0.45), width=5.8)
    head(c, x, 0.93, "Ile")
