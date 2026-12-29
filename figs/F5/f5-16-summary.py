"""F5, Chapter 16, fig:f5-16-summary (summary.md). What travels from an author to a stranger: a sheet with seven lines."""

import numpy as np

from _f5_16 import CODE, lines, sunflower, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.0
SHEET = ("question and drawing", "rule", "state variables, start", "parameters, units", "method and step", "check values", "licence and version")


def someone(c, x, y, fill):
    """A person at a table, seen from the front: head and shoulders."""
    c.path([(x - 0.27, y), (x - 0.25, y + 0.2), (x - 0.12, y + 0.3), (x + 0.12, y + 0.3), (x + 0.25, y + 0.2), (x + 0.27, y)], closed=True, color="ink",
           width=0.9, fill=fill)
    c.circle((x, y + 0.45), 0.15, color="ink", width=0.9, fill="white", n=30)
    for m in (-1, 1):
        c.circle((x + 0.05 * m, y + 0.48), 0.012, color=None, fill="ink", n=8)
    c.path([(x + 0.07 * k, y + 0.385 + 0.02 * k * k) for k in np.linspace(-1, 1, 7)], color="ink", width=0.8)


def table(c, x0, x1, y):
    c.segment((x0, y), (x1, y), color="ink", width=1.6)
    for x in (x0 + 0.1, x1 - 0.1):
        c.segment((x, y), (x, y - 0.35), color="ink", width=1.1)


def ess(c, x0, y0, wide, high, **kw):
    s = np.linspace(0, 1, 15)
    c.path(list(zip(x0 + wide * s, y0 + high / (1 + np.exp(-9 * (s - 0.5))), strict=True)), **kw)


@figure("f5-16-summary", size=(W, H), aspect="equal",
        alt="Left, an author at a table with a small sunflower. In the middle a parcel with seven lines: question and"
            " drawing; rule; state variables, start; parameters, units; method and step; check values; licence and version."
            " Right, a stranger at a table with a computer that shows an S-curve. An arrow leads from the author through the"
            " parcel to the stranger, and a second arrow named questions leads back.")
def summary(c):
    c.view(0, W, 0, H)
    base = 1.35
    table(c, 0.05, 1.25, base)
    someone(c, 0.4, base + 0.02, tint("accent", 0.8))
    sunflower(c, 1.0, base + 0.16, 0.5, head=0.11, most=0.16, width=0.6)
    c.polygon([(0.9, base + 0.17), (1.1, base + 0.17), (1.07, base + 0.01), (0.93, base + 0.01)], color="ink", width=0.8, fill=tint("rna", 0.6))
    c.text((0.62, 2.35), "author")
    table(c, 4.05, 5.24, base)
    someone(c, 4.92, base + 0.02, "white")
    c.rounded_rect(4.12, base + 0.1, 4.58, base + 0.44, 0.03, color="ink", width=0.9, fill="white")
    c.path([(4.27, base + 0.1), (4.23, base + 0.01), (4.47, base + 0.01), (4.43, base + 0.1)], color="ink", width=0.9)
    ess(c, 4.17, base + 0.15, 0.36, 0.23, color="accent", width=1.3)
    c.text((4.66, 2.35), "stranger")
    x0, x1, y0, y1 = 1.72, 3.6, 0.95, 2.85
    c.rounded_rect(x0, y0, x1, y1, 0.08, color="ink", width=1.0, fill=tint("membrane", 0.85))
    for k, words in enumerate(SHEET):
        c.text((x0 + 0.1, y1 - 0.2 - 0.25 * k), f"\\strut {k + 1}~~{words}", pos="right")
    c.arrow((1.32, 1.72), (x0 - 0.02, 1.72), width=1.4)
    c.arrow((x1 + 0.02, 1.72), (4.0, 1.72), width=1.4)
    c.spline([(4.66, 0.92), (4.2, 0.5), (2.66, 0.38), (1.1, 0.5), (0.65, 0.92)], color="ink", width=1.2, dash="dashed", arrow="->")
    c.text((2.66, 0.55), "questions")
