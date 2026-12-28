"""F1, Chapter 7, fig:fold-and-branch. Four ways a body wins back surface: a gut folded into villi, a lung branched
into alveoli, a leaf flattened thin, and a cell filled with many small mitochondria. Each keeps a large surface for a
small volume. Surfaces from Schmidt-Nielsen [schmidtnielsen1984], the gut from Helander [helander2014] and the lung
from Gehr, Bachofen and Weibel [gehr1978].
"""

from _f1_07 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f1-07-fold-and-branch", size=(w(1), 2.7), aspect="equal",
        alt="Four small panels in a row, each showing one way to win surface. First, a gut wall thrown into tall folds"
            " called villi, with a note that the folds multiply the surface about sixty times to around thirty square"
            " metres. Second, an airway that branches again and again and ends in a cluster of tiny round sacs, the"
            " alveoli, with a note of about one hundred and thirty square metres. Third, a leaf shown thin in cross"
            " section, so light and gas reach every cell across a short distance. Fourth, a single cell holding many"
            " small mitochondria rather than one large one. Below, a line reads: fold, branch, flatten or divide, each"
            " keeps a large surface for a small volume.")
def fold_and_branch(c):
    # panel 1: gut folded into villi
    c.segment((0.7, 2.1), (2.6, 2.1), color="ink", width=1.0)
    for i in range(6):
        x = 0.85 + i * 0.29
        c.rounded_rect(x, 2.1, x + 0.17, 3.0, 0.08, color="muted", width=0.7, fill=tint("accent", 0.85))
    c.text((1.65, 1.6), "gut: fold", pos="center", size="footnotesize", color="ink")
    c.label((1.65, 1.15), r"\approx 32\,\mathrm{m}^2", pos="center", size="footnotesize", color="accent")

    # panel 2: lung branched into alveoli
    bx = 4.3
    c.segment((bx, 2.0), (bx, 2.5), color="ink", width=1.0)
    c.segment((bx, 2.5), (bx - 0.35, 2.9), color="ink", width=0.9)
    c.segment((bx, 2.5), (bx + 0.35, 2.9), color="ink", width=0.9)
    tips = []
    for sx in (bx - 0.35, bx + 0.35):
        c.segment((sx, 2.9), (sx - 0.2, 3.2), color="ink", width=0.7)
        c.segment((sx, 2.9), (sx + 0.2, 3.2), color="ink", width=0.7)
        tips += [sx - 0.2, sx + 0.2]
    for tx in tips:
        c.circle((tx, 3.3), 0.12, color="muted", width=0.7, fill=tint("accent", 0.85))
    c.text((bx, 1.6), "lung: branch", pos="center", size="footnotesize", color="ink")
    c.label((bx, 1.15), r"\approx 130\,\mathrm{m}^2", pos="center", size="footnotesize", color="accent")

    # panel 3: leaf flattened thin
    c.rounded_rect(6.3, 2.5, 8.0, 2.78, 0.1, color="muted", width=0.8, fill=tint("accent", 0.85))
    for dx in (6.7, 7.15, 7.6):
        c.arrow((dx, 3.3), (dx, 2.9), color="muted", width=0.6)
        c.point((dx, 2.64), color="ink", r=1.0)
    c.text((7.15, 1.6), "leaf: flatten", pos="center", size="footnotesize", color="ink")
    c.text((7.15, 1.2), "short way in", pos="center", size="footnotesize", color="mutedtext")

    # panel 4: a cell full of small mitochondria
    c.circle((9.8, 2.75), 0.72, color="ink", width=1.0, fill=tint("ink", 0.97))
    spots = [(-0.38, 0.25), (-0.07, 0.45), (0.45, 0.02), (-0.02, 0.0), (0.25, -0.38),
             (-0.4, -0.2), (-0.1, -0.45), (0.3, 0.35)]
    for dx, dy in spots:
        c.circle((9.8 + dx, 2.75 + dy), 0.1, color="muted", width=0.6, fill=tint("accent", 0.85))
    c.text((9.8, 1.6), "cell: divide", pos="center", size="footnotesize", color="ink")
    c.text((9.8, 1.2), "many engines", pos="center", size="footnotesize", color="mutedtext")

    # the line along the bottom
    c.text((5.3, 0.4), "fold, branch, flatten or divide: a large surface for a small volume",
           pos="center", size="footnotesize", color="ink")
