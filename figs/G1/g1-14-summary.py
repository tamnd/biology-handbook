"""G1, Chapter 14, fig:summary. The three steps of reading a pedigree: read the symbols, assign the likely pattern,
then compute a risk. Each step is a box, and an arrow leads to the next.
"""

from _g1_14 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("g1-14-summary", size=(w(1), 2.0), aspect="equal",
        alt="Three boxes in a row joined by arrows that point from left to right. The first box reads read the"
            " symbols, who is affected and how they are joined. The second box reads assign the pattern, dominant"
            " or recessive, autosomal or X-linked. The third box reads compute the risk from the genotypes you"
            " can infer. The flow runs from reading to a pattern to a number.")
def summary(c):
    boxes = [
        ("1  Read the symbols", ["who is affected,", "how they are joined"]),
        ("2  Assign the pattern", ["dominant or recessive,", "autosomal or X-linked"]),
        ("3  Compute the risk", ["from the genotypes", "you can infer"]),
    ]
    bw, bh, y = 2.9, 1.5, 1.5
    gap = 0.55
    x0 = 0.15
    for i, (head, body) in enumerate(boxes):
        x = x0 + i * (bw + gap)
        c.rounded_rect(x, y - bh / 2, x + bw, y + bh / 2, 0.08, color="ink", width=1.0,
                       fill=tint("ink", 0.92))
        c.text((x + bw / 2, y + 0.42), head, pos="center", size="footnotesize")
        c.text((x + bw / 2, y - 0.12), body[0], pos="center", size="footnotesize", color="mutedtext")
        c.text((x + bw / 2, y - 0.46), body[1], pos="center", size="footnotesize", color="mutedtext")
        if i < len(boxes) - 1:
            ax = x + bw
            c.arrow((ax + 0.08, y), (ax + gap - 0.08, y), color="accent", width=1.4)
