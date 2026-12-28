"""C1, Chapter 10, fig:crawl-strip (05-how-a-cell-crawls.md). A cell crawls in four steps: grow the front, grip,
pull the body up, let go at the rear and reuse the beads. The panels match mech:crawl. Our own drawing, not to
scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_10 import THREAD, lead


CODE = "C1"

PANELS = 4          # one step of the picture for each step of the mechanism


def cell(c, x, y, tail, body, front, old=None):
    """A crawling cell from the side, on the ground at the height `y`: tail, body and front are places in inches from
    `x`. The body is a mound, the front a thin sheet. old: the place of the front one moment earlier."""
    pts = [(tail, 0), (tail - 0.02, 0.07), (tail + 0.14, 0.17), (body - 0.3, 0.42), (body, 0.6), (body + 0.3, 0.47), (body + 0.55, 0.23),
           (front - 0.35, 0.165), (front - 0.03, 0.15), (front + 0.02, 0.07), (front, 0)]
    top = shape.spline(np.array(pts))
    c.polygon(np.vstack([top, [(tail, 0)]]) + np.array([x, y]), fill=tint("ink", 0.93), color="ink", width=1.2)
    c.polygon(shape.place(shape.blob(0.19, 0.13), (x + body - 0.02, y + 0.33)), fill=tint("dna", 0.7), color="dna", width=0.8)
    if old is not None:
        c.segment((x + old, y + 0.01), (x + old, y + 0.16), color="muted", width=0.9, dash="dashed")


def threads(c, x, y, ends, color="accent"):
    """Actin filaments in the front sheet, each as a short line of beads that ends at a place in `ends`."""
    for k, e in enumerate(ends):
        c.segment((x + e - 0.24, y + 0.045 + 0.035 * (k % 3)), (x + e, y + 0.045 + 0.035 * (k % 3)), color=color, width=1.2)


def grips(c, x, y, places, color="accent"):
    """Grips: short feet through the underside of the cell into the ground."""
    for p in places:
        c.segment((x + p, y + 0.08), (x + p, y - 0.05), color=color, width=1.6)
        c.segment((x + p - 0.045, y - 0.05), (x + p + 0.045, y - 0.05), color=color, width=1.6)


@figure("c1-10-crawl-strip", size=(5.3, 3.3), alt="Four panels of a crawling cell seen from the side, moving right. Panel 1: short actin filaments grow "
            "against the front membrane and push it out into a thin sheet. Panel 2: grips form under the new front and "
            "anchor to the ground. Panel 3: myosin motors pull the body forward towards the grips. Panel 4: at the "
            "rear the grips release and the actin is taken apart into beads that move forward. The whole cell has "
            "advanced one step.")
def crawl_strip(c):
    inches(c, 5.3, 3.3)
    for k, words in enumerate(("grow at the front", "grip the ground", "pull the body up", "let go, reuse beads")):
        x, y = 0.1 + 2.7 * (k % 2), 2.0 - 1.62 * (k // 2)
        c.segment((x - 0.06, y), (x + 2.36, y), color="ink", width=1.0)
        for u in np.arange(x, x + 2.36, 0.12):
            c.segment((u, y), (u - 0.05, y - 0.05), color="muted", width=0.5)
        c.text((x - 0.06, y + 0.98), str(k + 1), pos="right", color="accent", gap=0)
        c.text((x + 0.12, y + 0.98), words, pos="right", gap=0)
        if k == 0:
            cell(c, x, y, 0.1, 0.7, 1.95, old=1.7)
            threads(c, x, y, (1.92, 1.88, 1.92, 1.62, 1.58, 1.62))
            c.arrow((x + 2.03, y + 0.09), (x + 2.3, y + 0.09), color="accent", width=1.4)
            lead(c, (x + 1.7, y + 0.44), (x + 1.75, y + 0.12))
            c.text((x + 1.7, y + 0.42), "actin", pos="above", color="accent", gap=1.0)
        elif k == 1:
            cell(c, x, y, 0.1, 0.7, 1.95)
            threads(c, x, y, (1.92, 1.88, 1.92, 1.62, 1.58, 1.62), color=THREAD)
            grips(c, x, y, (1.45, 1.62, 1.79), "accent")
            lead(c, (x + 1.82, y + 0.44), (x + 1.62, y + 0.03))
            c.text((x + 1.82, y + 0.42), "grips", pos="above", color="accent", gap=1.0)
        elif k == 2:
            cell(c, x, y, 0.1, 1.0, 1.95)
            threads(c, x, y, (1.92, 1.88, 1.92), color=THREAD)
            grips(c, x, y, (1.45, 1.62, 1.79), THREAD)
            for u, h in ((0.45, 0.09), (0.72, 0.13), (1.0, 0.1)):
                c.segment((x + u - 0.1, y + h), (x + u + 0.1, y + h), color="accent", width=1.6)
                for q in (-1, 1):
                    for w in (-1, 1):
                        c.segment((x + u + q * 0.1, y + h), (x + u + q * 0.13, y + h + 0.03 * w), color="accent", width=1.0)
            lead(c, (x + 0.42, y + 0.44), (x + 0.45, y + 0.11))
            c.text((x + 0.4, y + 0.42), "myosin", pos="above", color="accent", gap=1.0)
            c.arrow((x + 1.36, y + 0.5), (x + 1.72, y + 0.5), color="accent", width=1.6)
        else:
            c.segment((x + 0.1, y + 0.01), (x + 0.1, y + 0.3), color="muted", width=0.9, dash="dashed")
            cell(c, x, y, 0.42, 1.0, 1.95)
            threads(c, x, y, (1.92, 1.88, 1.92), color=THREAD)
            grips(c, x, y, (1.45, 1.62, 1.79), THREAD)
            for u in (0.55, 0.64, 0.73, 0.84, 0.97, 1.1):
                c.circle((x + u, y + 0.08), 0.026, fill=tint("accent", 0.4), color="accent", width=0.6)
            c.path(shape.spline(np.array([(x + 0.62, y + 0.145), (x + 0.86, y + 0.17), (x + 1.16, y + 0.145)])), color="accent", width=1.0, arrow="->")
            c.arrow((x + 0.1, y + 0.36), (x + 0.42, y + 0.36), color="accent", width=1.4)
            c.text((x - 0.04, y + 0.4), "one step", pos="above right", color="accent", gap=0)
