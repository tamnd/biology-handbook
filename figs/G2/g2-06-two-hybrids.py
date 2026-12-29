"""G2, Chapter 6, fig:g2-06-two-hybrids. The mouse gene for beta-globin with its message, and with the longer RNA.

Lengths to scale after Tilghman and others (1978): an insert of about 550 base pairs behind the codon of residue 104. The
parts of the message before and behind it are 370 and 260 bases, close to the human message of the data set."""

import numpy as np
from _g2_06 import CODE, DNA1, DNA2, FIVE, RNA, THREE, inch  # noqa: F401
from bhb.figlib import figure

KB = 2.55
BEFORE, INSERT, BEHIND = 0.37 * KB, 0.55 * KB, 0.26 * KB
G = 0.05  # the distance of two paired strands


@figure(
    "g2-06-two-hybrids",
    size=(5.29, 3.4),
    alt=(
        "Two panels, each with the two blue strands of a piece of DNA and an orange RNA. Panel a: the finished message pairs with one strand at "
        "two places, and at each place the other strand is pushed up into an arch. Between the two arches a loop of "
        "double DNA stands up from the message. Panel b: the longer RNA from the nucleus pairs with the DNA along one unbroken stretch, "
        "and there is a single long arch and no double loop. In both panels the 5' end of the RNA is on the left."
    ))
def two_hybrids(c):
    inch(c)
    total = BEFORE + INSERT + BEHIND
    x0 = 0.95

    def double(p, q):
        for d, col in ((0, DNA1), (G, DNA2)):
            c.path([(p[0], p[1] + d), (q[0], q[1] + d)], color=col, width=1.4)

    def arch(a, b, y, h):
        t = np.linspace(0, 1, 16)
        c.spline([(a + (b - a) * s, y + G + h * np.sin(np.pi * s) ** 0.9) for s in t], color=DNA2, width=1.4)

    def rna(a, b, y):
        c.path([(a, y - G), (b, y - G)], color=RNA, width=2.0)
        c.text((a, y - G), FIVE, pos="below", gap=3)
        c.text((b, y - G), THREE, pos="below", gap=3)

    # (a) the finished message
    y = 2.0
    c.text((0, 3.25), r"\strut\textbf{(a)}~with the finished message", pos="right", gap=0)
    m = x0 + BEFORE + 0.25
    double((0.15, y), (x0 + 0.25, y))
    a, b = x0 + 0.25, m
    arch(a, b, y, 0.2)
    foot = 0.06
    c.path([(a, y), (b, y)], color=DNA1, width=1.4)
    t = np.linspace(0, 1, 41)
    drop = np.stack([b + foot * t - 0.25 * np.sin(2 * np.pi * t) * np.sin(np.pi * t) ** 1.6, y + 0.6 * (1 - np.cos(2 * np.pi * t)) / 2], axis=1)
    assert abs(np.linalg.norm(np.diff(drop, axis=0), axis=1).sum() - INSERT) < 0.08  # the loop has its length
    c.spline(drop, color=DNA1, width=1.4)
    d = np.gradient(drop, axis=0)
    norm = np.stack([-d[:, 1], d[:, 0]], axis=1) / np.linalg.norm(d, axis=1)[:, None]
    out = drop + G * norm
    c.spline([(b, y + G), *[q for q in out if q[1] > y + 0.12], (b + foot, y + G)], color=DNA2, width=1.4)
    e = b + foot + BEHIND
    c.path([(b + foot, y), (e, y)], color=DNA1, width=1.4)
    arch(b + foot, e, y, 0.17)
    double((e, y), (e + 0.75, y))
    rna(a, e, y)
    c.text((b + foot / 2, y + 0.68), "insert", pos="above", gap=2)
    c.text((e + 0.45, y + G), "DNA", pos="above", gap=3)
    c.text(((a + b) / 2, y - G), "message", pos="below", gap=4)
    # (b) the longer RNA
    y = 0.42
    c.text((0, 1.33), r"\strut\textbf{(b)}~with the long RNA of the nucleus", pos="right", gap=0)
    double((0.15, y), (x0, y))
    c.path([(x0, y), (x0 + total, y)], color=DNA1, width=1.4)
    arch(x0, x0 + total, y, 0.42)
    double((x0 + total, y), (x0 + total + 0.75, y))
    rna(x0, x0 + total, y)
    c.text((x0 + total / 2, y - G), "long RNA", pos="below", gap=4)
