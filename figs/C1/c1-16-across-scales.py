"""C1, Chapter 16, fig:across-scales. The one idea, read at six sizes: from a single gene switched on, up to two
mammals that run the same plan at different speeds. Schematic, not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import bio, figure, tint
from bhb.figlib.bio import shape
from _c1_16 import COMMIT, MATURE, STEM, cell, core, gene, strand, w

CODE = "C1"


@figure("c1-16-across-scales", size=(w(1), 1.85),
        alt="Six stops in a row, joined by arrows. First, a single gene switched on along a strand of DNA. Second, "
            "one cell that has built one tool. Third, a tissue of one kind of cell fed by a stem cell in its niche. "
            "Fourth, an organ made of several tissues. Fifth, a whole body that keeps its cell families in balance. "
            "Sixth, a mouse and a human, the same plan run at different speeds. Not to scale.")
def across_scales(c):
    inches(c, w(1), 1.85)
    y, xs = 1.05, [0.4 + 0.83 * k for k in range(6)]
    for x, words in zip([*xs[:5], 4.66], (r"a gene\\on", r"a cell,\\one job", r"a tissue and\\its stem cell", "an organ", "a body",
                             r"one plan,\\two speeds"), strict=True):
        lines(c, (x, 0.45), words, pos="below")
    for k, (a, b) in enumerate(((0.35, 0.35), (0.33, 0.36), (0.35, 0.35), (0.35, 0.28), (0.28, 0.42))):
        c.arrow((xs[k] + a, y), (xs[k + 1] - b + 0.02, y), color="muted")
    strand(c, xs[0] - 0.3, xs[0] + 0.3, y)
    gene(c, (xs[0] + 0.04, y), 0.34, 0.11, "on", copy=True)
    cell(c, (xs[1], y), 0.28, MATURE, "scale")
    for a, b in ((0.17, -0.02), (0.13, -0.14), (0.02, -0.18), (0.19, 0.1), (-0.12, -0.15)):
        c.circle((xs[1] + a, y + b), 0.026, color=COMMIT, width=0.4, fill=tint(COMMIT, 0.4))
    for i in range(4):
        u = xs[2] - 0.225 + 0.15 * i
        c.rounded_rect(u - 0.075, y - 0.1, u + 0.075, y + 0.28, 0.03, color=MATURE, width=0.8, fill=tint(MATURE, 0.84))
        core(c, (u, y + 0.02), 0.045, f"sheet{i}")
    cell(c, (xs[2], y - 0.24), 0.13, STEM, "niche")
    ring = shape.blob(0.3, 0.29, 0.05, shape.rng("organ"))
    for s, col, k in ((1.0, "energy", 0.7), (0.72, "muted", 0.75), (0.52, MATURE, 0.7), (0.3, "muted", 1.0)):
        out = shape.place(ring, (xs[3], y), 0, s)
        c.spline(out, color=col, width=0.8, closed=True, fill="white" if k == 1.0 else tint(col, k))
    bio.person(c, (xs[4], 0.5), long=1.1, level=1)
    bio.mouse(c, at=(xs[5] - 0.38, 0.5), long=0.22)
    bio.person(c, (xs[5] + 0.38, 0.5), long=1.1, level=1)
