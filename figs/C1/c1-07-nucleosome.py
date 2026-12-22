"""C1, Chapter 7, fig:nucleosome (04-beads-fibres-and-chromosomes.md). One nucleosome: eight histone chains make a
squat spool, and about 147 base pairs of double-stranded DNA wind a little under two turns (about 1.65) around its rim,
then a short free linker leads on to the next spool (luger1997). A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, HISTONE

CODE = "C1"


def spool(c, x0, y0, rx, hy, faint=False):
    """A squat histone cylinder seen a little from the side."""
    col = "muted" if faint else HISTONE
    k = 0.8 if faint else 0.45
    t = np.linspace(0, 2 * np.pi, 60)
    c.polygon([(x0 - rx, y0 - hy), (x0 - rx, y0 + hy), (x0 + rx, y0 + hy), (x0 + rx, y0 - hy)],
              fill=tint(col, k), color=None)
    c.polygon(np.stack([x0 + rx * np.cos(t), y0 + hy + 0.32 * rx * np.sin(t)], axis=1),
              fill=tint(col, max(k - 0.15, 0.0)), color=col, width=1.0)
    tb = np.linspace(np.pi, 2 * np.pi, 40)      # the front of the squat base
    c.polyline(np.stack([x0 + rx * np.cos(tb), (y0 - hy) + 0.32 * rx * np.sin(tb)], axis=1), color=col, width=1.0)
    c.segment((x0 - rx, y0 - hy), (x0 - rx, y0 + hy), color=col, width=1.0)
    c.segment((x0 + rx, y0 - hy), (x0 + rx, y0 + hy), color=col, width=1.0)
    if not faint:
        for dx in (-0.5 * rx, 0.0, 0.5 * rx):          # a hint of the eight chains
            c.segment((x0 + dx, y0 - hy + 0.1), (x0 + dx, y0 + hy - 0.1), color=col, width=0.5)


@figure("c1-07-nucleosome", size=(3.45, 2.7),
        alt="One nucleosome. A squat cylinder of eight histone chains, with a ribbon of double-stranded DNA wound a "
            "little under two turns around its rim. A short free linker of DNA leads on to a faint next spool.")
def nucleosome(c):
    spool(c, 2.6, 0.9, 0.9, 0.6, faint=True)            # the next spool, faint
    spool(c, 0.0, 0.0, 1.35, 0.75)
    # the DNA ribbon winding about 1.65 turns around the rim
    t = np.linspace(-0.35 * np.pi, 2.95 * np.pi, 240)
    x = 1.62 * np.cos(t)
    y = 0.40 * np.sin(t) + 0.33 * (t / (2.95 * np.pi))
    c.polyline(np.stack([x, y], axis=1), color=DNA, width=2.6)
    # the linker leading on to the next spool
    c.spline([(1.55, 0.78), (2.0, 1.1), (1.9, 1.2)], color=DNA, width=2.6)
    c.text((0.0, -1.5), "147 base pairs", pos="below")
    c.text((0.0, 2.0), "8 histones", pos="above", color=HISTONE)
    c.text((2.3, 1.75), "linker", pos="above", color="muted", size="footnotesize")
