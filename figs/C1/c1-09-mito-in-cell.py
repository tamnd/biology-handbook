"""C1, Chapter 9, fig:mito-in-cell (02-the-mitochondrion.md). Two liver cells at the same scale. The fed cell holds
many small separate mitochondria; the fasted cell holds fewer, larger ones, some joined into a net. The counts are
read from numbers.yaml (parlakgul2024). A drawing to a loose scale: it shows the pattern, not every body."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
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


@figure("c1-09-mito-in-cell", size=(4.8, 2.9),
        alt="Two liver cells side by side at the same scale, each a rounded box with a large nucleus. The left"
            " cell, labelled fed, is filled with about thirty small separate mitochondria drawn as short rods. The"
            " right cell, labelled fasted, holds about a dozen larger mitochondria, some of them long and joined."
            " Below stand the real counts, about 2,500 to 3,000 and about 1,000, and the mean volumes; the drawing"
            " shows the pattern, not every body.")
def mito_in_cell(c):
    inches(c, 4.8, 2.9)
    rs = np.random.RandomState(11)
    for x, state in ((1.17, "fed"), (3.51, "fasted")):
        at = np.array([x, 1.7])
        cell = shape.place(shape.blob(1.1, 0.98, 0.03, shape.rng("liver", state), power=3.2), at)
        c.polygon(cell, fill=tint("muted", 0.93), color=OUTER, width=1.7)
        core = at + [0.0, 0.05]
        c.circle(tuple(core), 0.36, fill=tint("dna", 0.8), color="dna", width=1.1)
        c.text(tuple(core), "nucleus", pos="center", color="dna", size="footnotesize")
        taken = []

        def fits(line, far):
            q = shape.resample(np.asarray(line, float), step=0.03)
            if not shape.inside(shape.offset(cell, -0.1), q).all() or np.hypot(*(q - core).T).min() < 0.36 + far:
                return False
            return all(np.hypot(*(q[:, None] - t[None]).reshape(-1, 2).T).min() > far + 0.03 for t in taken)
        plan = [(0.13, 0.085, 0)] * 30 if state == "fed" else (
            [(0.62, 0.115, 1), (0.52, 0.115, -1), (0.46, 0.115, 1)] + [(0.2, 0.115, 0)] * 9)
        for long, wide, bow in plan:
            for _ in range(6000):
                p = at + rs.uniform(-1.05, 1.05, 2)
                t = rs.uniform(0, np.pi)
                d, n = np.array([np.cos(t), np.sin(t)]), np.array([-np.sin(t), np.cos(t)])
                u = np.linspace(-1, 1, 15)[:, None]
                line = p + u * long / 2 * d + bow * 0.18 * long * (1 - u ** 2) * n
                if fits(line, wide / 2 + (0.055 if state == "fed" else 0.07)):
                    taken.append(shape.resample(line, step=0.03))
                    c.polygon(shape.tube(line, wide), fill=tint(INNER, 0.55), color=INNER, width=0.9)
                    break
        c.text((x, 0.68), state, pos="below", color=INNER, gap=0)
    assert (FED_LO, FED_HI, FASTED) == (2500, 3000, 1000)
    c.text((1.17, 0.46), "about 2,500 to 3,000", pos="below", gap=0)
    c.text((3.51, 0.46), "about 1,000", pos="below", gap=0)
    c.label((1.17, 0.24), r"\text{mean } 1.1\ \mu\mathrm{m}^3", pos="below", gap=0)
    c.label((3.51, 0.24), r"\text{mean } 2.5\ \mu\mathrm{m}^3", pos="below", gap=0)
