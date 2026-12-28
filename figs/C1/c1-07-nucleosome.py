"""C1, Chapter 7, fig:nucleosome (04-beads-fibres-and-chromosomes.md). One nucleosome: eight histone chains make a
squat spool, and about 147 base pairs of double-stranded DNA wind a little under two turns (about 1.65) around its rim,
then a short free linker leads on to the next spool (luger1997). A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_07 import DNA, HISTONE


CODE = "C1"


def spool(c, at, rx, high, faint=False):
    """Eight histone chains in two layers of four: a squat cylinder seen a little from above."""
    x, y = at
    col, k = ("muted", 0.85) if faint else (HISTONE, 0.6)
    ry = 0.26 * rx
    t = np.linspace(0, 2 * np.pi, 80)
    low = np.linspace(np.pi, 2 * np.pi, 40)
    side = np.vstack([np.stack([x + rx * np.cos(low), y - high / 2 + ry * np.sin(low)], axis=1),
                      np.stack([x + rx * np.cos(low[::-1]), y + high / 2 + ry * np.sin(low[::-1])], axis=1)])
    c.polygon(side, fill=tint(col, k), color=col, width=1.0)
    c.polyline(np.stack([x + rx * np.cos(low), y + ry * np.sin(low)], axis=1), color=col, width=0.6)
    for a in (-0.5, 0.5):
        u = rx * a
        c.segment((x + u, y - high / 2 - ry * 0.87), (x + u, y + high / 2 - ry * 0.87), color=col, width=0.6)
    c.polygon(np.stack([x + rx * np.cos(t), y + high / 2 + ry * np.sin(t)], axis=1), fill=tint(col, k + 0.1), color=col,
              width=1.0)
    for a in (55, 145):
        d = np.radians(a)
        c.segment((x - rx * np.cos(d), y + high / 2 - ry * np.sin(d)), (x + rx * np.cos(d), y + high / 2 + ry * np.sin(d)),
                  color=col, width=0.6)


def thread(c, pts, faint=False):
    """The DNA as a ribbon with two edges."""
    c.polyline(pts, color=tint(DNA, 0.55) if faint else DNA, width=5.0)
    c.polyline(pts, color=tint(DNA, 0.92 if faint else 0.72), width=3.0)


@figure("c1-07-nucleosome", size=(3.7, 2.15),
        alt="One nucleosome. A squat cylinder of eight histone chains, with a ribbon of double-stranded DNA wound a "
            "little under two turns around its rim. A short free linker of DNA leads on to a faint next spool.")
def nucleosome(c):
    inches(c, 3.7, 2.15)
    at, rx = np.array([0.98, 1.0]), 0.8
    # The thread comes in at the left front, goes 1.65 turns round the rim and leaves at the right.
    turns = 1.65
    a = np.linspace(-90 - 360 * (turns - 1.65) - 130, -220 + 360 * turns, 400)

    def ring(d):
        s = (d - a[0]) / (a[-1] - a[0])
        return np.stack([at[0] + (rx + 0.05) * np.cos(np.radians(d)), at[1] - 0.24 + 0.48 * s +
                         0.26 * (rx + 0.05) * np.sin(np.radians(d))], axis=1)
    back = np.sin(np.radians(a)) > 0
    cuts = np.flatnonzero(np.diff(back.astype(int))) + 1
    pieces = [(p, back[p[0]]) for p in np.split(np.arange(len(a)), cuts)]
    for p, behind in pieces:
        if behind:
            thread(c, ring(a[max(p[0] - 3, 0):p[-1] + 4]))
    spool(c, at, rx, 0.62)
    for p, behind in pieces:
        if not behind:
            thread(c, ring(a[max(p[0] - 3, 0):p[-1] + 4]))
    end = ring(a[-1:])[0]
    spool(c, (3.12, 1.32), 0.34, 0.27, faint=True)
    d = ring(a[-2:])
    out = (d[1] - d[0]) / np.hypot(*(d[1] - d[0]))
    thread(c, shape.spline(np.array([end, end + 0.25 * out, (2.3, 1.62), (2.62, 1.32), (2.84, 1.22), (3.14, 1.2), (3.42, 1.26)])))
    c.text((0.98, 0.18), "147 base pairs, 1.65 turns", pos="center", color=DNA)
    c.text((0.0, 1.93), "8 histones", pos="right", gap=0, color=HISTONE)
    c.segment((0.45, 1.83), (0.75, 1.4), color="muted", width=0.6)
    c.text((2.35, 1.72), "linker", pos="above")
    lines(c, (3.12, 0.82), r"the next\\spool", color="muted")
