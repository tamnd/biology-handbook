"""C1, Chapter 9, fig:mito-in-cell (02-the-mitochondrion.md). Two liver cells at the same scale. The fed cell holds
many small separate mitochondria; the fasted cell holds fewer, larger ones, some joined into a net. The counts are
read from numbers.yaml (parlakgul2024). A drawing to a loose scale: it shows the pattern, not every body."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import INNER, OUTER, mito, numbers

CODE = "C1"

N = numbers("hepatocyte-mitochondria-fed", "hepatocyte-mitochondria-fasted")
FED_LO = N["hepatocyte-mitochondria-fed"]["low"]
FED_HI = N["hepatocyte-mitochondria-fed"]["high"]
FASTED = N["hepatocyte-mitochondria-fasted"]["value"]
assert (FED_LO, FED_HI, FASTED) == (2500, 3000, 1000), (FED_LO, FED_HI, FASTED)


def cell(c, cx, cy, w, h, label):
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.3,
                   color=OUTER, width=1.8, fill=tint("muted", 0.95))
    c.circle((cx - 0.28 * w, cy + 0.22 * h), 0.22 * h, fill=tint("dna", 0.8), color="dna", width=1.2)
    c.text((cx - 0.28 * w, cy + 0.22 * h), "nucleus", pos="center")
    c.text((cx, cy - h / 2 - 0.22), label, pos="below")


def small_rod(c, cx, cy, horizontal):
    """A short rod-shaped mitochondrion, a capsule of length 0.3 and thickness 0.12."""
    half_l, half_t = 0.15, 0.06
    if horizontal:
        x0, y0, x1, y1 = cx - half_l, cy - half_t, cx + half_l, cy + half_t
    else:
        x0, y0, x1, y1 = cx - half_t, cy - half_l, cx + half_t, cy + half_l
    c.rounded_rect(x0, y0, x1, y1, half_t, color=INNER, width=1.0, fill=tint(INNER, 0.55))


@figure("c1-09-mito-in-cell", size=(4.8, 2.9),
        alt="Two liver cells side by side at the same scale, each a rounded box with a large nucleus. The left cell, "
            "labelled fed, is filled with about thirty small separate mitochondria drawn as short rods. The right "
            "cell, labelled fasted, holds about a dozen larger mitochondria, some of them long and joined. A note says "
            "the real counts are about 2,500 and about 1,000; the drawing shows the pattern, not every body.")
def mito_in_cell(c):
    w, h = 2.0, 2.3
    cell(c, 0.0, 0.0, w, h, "fed")
    cell(c, 2.7, 0.0, w, h, "fasted")
    rng = np.random.default_rng(7)
    placed = []
    nuc = (-0.28 * w, 0.22 * h, 0.22 * h)              # the nucleus to keep clear of (x, y, radius)
    for _ in range(600):
        if len(placed) >= 30:
            break
        px = rng.uniform(-0.40 * w, 0.40 * w)
        py = rng.uniform(-0.40 * h, 0.40 * h)
        if (px - nuc[0]) ** 2 + (py - nuc[1]) ** 2 < (nuc[2] + 0.18) ** 2:
            continue
        if all((px - qx) ** 2 + (py - qy) ** 2 > 0.075 for qx, qy in placed):
            placed.append((px, py))
            small_rod(c, px, py, bool(rng.integers(2)))
    for cx, cy, ln in [(3.0, 0.62, 0.8), (3.55, 0.5, 0.5), (3.3, -0.05, 1.0), (2.45, -0.2, 0.6),
                       (3.05, -0.35, 0.55), (2.55, -0.62, 0.8), (3.2, -0.66, 0.55), (3.55, -0.1, 0.4)]:
        mito(c, cx, cy, ln, 0.26, cristae=max(3, int(ln * 5)))
    c.label((0.0, -1.55), r"\text{fed: about } 2{,}500 \text{ to } 3{,}000\text{, mean } 1.1\ \mu\mathrm{m}^3",
            pos="below")
    c.label((2.7, -1.55), r"\text{fasted: about } 1{,}000\text{, mean } 2.5\ \mu\mathrm{m}^3", pos="below")
    c.text((1.35, -1.95), "the drawing shows the pattern, not every body", pos="below", color="muted")
