"""C1, Chapter 16, fig:potency-ladder. Potency narrows from the totipotent egg down to a cell of one kind. Schematic,
not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure, tint

from _c1_16 import COMMIT, STEM, cell, egg, w

CODE = "C1"


@figure("c1-16-potency-ladder", size=(w(0.8), 3.2), alt="A ladder of four rungs, widest at the top and narrowing down. Top, totipotent: the fertilised egg, makes "
            "body and placenta. Next, pluripotent: an embryonic stem cell, makes every cell of the body. Next, "
            "multipotent: a blood stem cell, makes the blood family. Bottom, unipotent: a cell of one kind only. A "
            "downward arrow on the left is labelled differentiation; a faint upward arrow on the right is reprogramming.")
def potency_ladder(c):
    inches(c, w(0.8), 3.2)
    x = 2.08
    rungs = ((2.8, r"totipotent\\body and placenta"), (2.5, r"pluripotent\\every cell of the body"),
             (2.05, r"multipotent\\the blood family"), (1.7, r"unipotent\\one kind only"))
    for k, (wide, words) in enumerate(rungs):
        y = 2.72 - 0.66 * k
        c.rounded_rect(x - wide / 2, y - 0.27, x + wide / 2, y + 0.27, 0.08, color="muted", width=0.8, fill=tint("muted", 0.92))
        p = (x - wide / 2 + 0.27, y)
        if k == 0:
            egg(c, p, 0.2)
        else:
            cell(c, p, 0.17, (STEM, STEM, COMMIT)[k - 1], f"rung{k}")
        lines(c, (p[0] + 0.24, y), words, pos="right", align="left")
    c.arrow((0.42, 2.9), (0.96, 0.46), width=1.5)
    c.arrow((3.2, 0.46), (3.74, 2.9), color="muted", width=1.1, dash="dashed")
    c.text((0.0, 0.26), "differentiation", pos="right", gap=0)
    lines(c, (4.1, 0.2), r"reprogramming\\(Section 6)", pos="left", align="right", color="mutedtext")
