"""G1, Chapter 13, fig:summary. The turn of the chapter as a decision chart. You cross the parents both ways and

compare. If the two agree, the gene is an ordinary one on a chromosome, read with a Punnett square. If the two
disagree, one of four patterns outside Mendel's rules is at work, and the shape of the disagreement names it.
"""

from _g1_13 import CODE, w  # noqa: F401
from bhb.figlib import figure


def box(c, cx, cy, half_w, half_h, lines, fill="white", color="ink"):
    c.rounded_rect(cx - half_w, cy - half_h, cx + half_w, cy + half_h, 0.12, color=color, width=1.0, fill=fill)
    n = len(lines)
    for k, line in enumerate(lines):
        c.text((cx, cy + (n - 1) * 0.21 - k * 0.42), line, pos="center", size="footnotesize")


@figure("g1-13-summary", size=(w(0.95), 3.55), aspect="auto",
        alt="A decision chart. At the top a box reads: cross the parents both ways and compare. One arrow, marked the"
            " two agree, leads to a box reading an ordinary gene on a chromosome, read it with a Punnett square. A"
            " second arrow, marked the two disagree, leads to a fan of four boxes: a gene outside the nucleus,"
            " inherited through the mother; the mother's genotype sets the phenotype, one generation behind; the"
            " parent of origin sets how the gene acts, which is imprinting; and the gene rigs the fair split, a"
            " selfish element. A line below reads: the reciprocal cross finds the direction; its shape names the"
            " cause.")
def summary(c):
    box(c, 6.0, 9.1, 3.3, 0.5, ["cross the parents both ways and compare"], fill="light")

    # the two agree: an ordinary gene
    c.arrow((5.2, 8.6), (2.6, 7.7), color="muted", width=1.0)
    c.text((3.0, 8.5), "the two agree", pos="center", size="footnotesize", color="mutedtext")
    box(c, 2.6, 7.0, 2.3, 0.75, ["an ordinary gene", "on a chromosome;", "read it with a", "Punnett square"])

    # the two disagree: four patterns
    c.arrow((7.0, 8.6), (8.3, 7.9), color="ink", width=1.0)
    c.text((8.6, 8.5), "the two disagree", pos="center", size="footnotesize")
    boxes = [
        (7.3, ["a gene outside the nucleus, inherited through the mother"]),
        (5.5, ["the mother's genotype sets the phenotype, one generation behind"]),
        (3.7, ["the parent of origin sets how the gene acts (imprinting)"]),
        (1.9, ["the gene rigs the fair split (a selfish element)"]),
    ]
    for cy, lines in boxes:
        wrapped = _wrap(lines[0], 34)
        box(c, 8.6, cy, 3.0, 0.1 + 0.21 * len(wrapped), wrapped)

    c.text((6.0, 0.4), "the reciprocal cross finds the direction; its shape names the cause", pos="center",
           size="footnotesize")


def _wrap(text, width):
    words, lines, line = text.split(), [], ""
    for word in words:
        if len(line) + len(word) + 1 > width and line:
            lines.append(line)
            line = word
        else:
            line = f"{line} {word}".strip()
    if line:
        lines.append(line)
    return lines
