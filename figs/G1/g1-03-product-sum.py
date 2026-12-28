"""G1, Chapter 3, fig:product-sum. The probability tree of a self-fertilised hybrid: two draws, the chance of a path
found by multiplying, the chance of a seed kind found by adding the paths that reach it.
"""

from _g1_03 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-03-product-sum", size=(w(0.95), 3.0), aspect="auto",
        alt="A probability tree for a self-fertilised hybrid. On the left a single point splits into two branches for"
            " the pollen draw, each labelled one half: round factor R and wrinkled factor r. Each of those splits"
            " again into two branches for the egg draw, each labelled one half, giving four end points: R with R, R"
            " with r, r with R, r with r. Beside each end point is the product of the two halves, one quarter. A"
            " bracket on the right groups the four ends into seed kinds: the single RR end is round-breeding, chance"
            " one quarter; the two mixed ends Rr and rR are added to give the hybrid, chance one half; the single rr"
            " end is wrinkled, chance one quarter. A note reads multiply along a branch, add across the branches that"
            " give the same seed.")
def product_sum(c):
    root = (0.5, 3.0)
    p = [(3.0, 4.5), (3.0, 1.5)]            # pollen draws: R (top), r (bottom)
    ends = [(5.8, 5.3), (5.8, 3.7), (5.8, 2.3), (5.8, 0.7)]
    labels = ["R, R", "R, r", "r, R", "r, r"]
    # pollen branches
    c.segment(root, p[0], color="ink", width=1.0)
    c.segment(root, p[1], color="ink", width=1.0)
    c.text((1.6, 4.0), r"\tfrac{1}{2}", pos="above", size="footnotesize", math=True)
    c.text((1.6, 2.0), r"\tfrac{1}{2}", pos="below", size="footnotesize", math=True)
    c.text((3.0, 4.52), "R", pos="above", size="footnotesize")
    c.text((3.0, 1.48), "r", pos="below", size="footnotesize")
    # egg branches
    pairs = [(p[0], ends[0]), (p[0], ends[1]), (p[1], ends[2]), (p[1], ends[3])]
    for a, b in pairs:
        c.segment(a, b, color="ink", width=1.0)
    for e, lab in zip(ends, labels):
        c.text((e[0], e[1]), lab, pos="right", size="footnotesize")
        c.text((e[0] + 0.9, e[1]), r"\tfrac{1}{4}", pos="right", size="footnotesize", math=True)
    # half labels on egg draws
    c.text((4.4, 5.0), r"\tfrac{1}{2}", pos="above", size="footnotesize", math=True)
    c.text((4.3, 4.1), r"\tfrac{1}{2}", pos="below", size="footnotesize", math=True)
    c.text((4.4, 2.0), r"\tfrac{1}{2}", pos="above", size="footnotesize", math=True)
    c.text((4.3, 1.1), r"\tfrac{1}{2}", pos="below", size="footnotesize", math=True)
    # grouping braces on the right
    xb = 7.8
    c.brace((xb, 5.5), (xb, 5.1), "round-breeding, 1/4", math=False)
    c.brace((xb, 3.9), (xb, 2.1), "hybrid, 1/2", math=False)
    c.brace((xb, 0.9), (xb, 0.5), "wrinkled, 1/4", math=False)
    # note
    c.text((4.0, -0.2), "multiply along a branch, add across the branches that give the same seed",
           pos="center", size="footnotesize", color="mutedtext")
