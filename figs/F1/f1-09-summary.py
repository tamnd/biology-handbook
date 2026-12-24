"""F1, Chapter 9, fig:summary. The chapter in one picture: one rule, t = N / k, worked at three sizes, from one

protein to one genome to one whole cell. The floor bar under the last box marks the shortest division time.
"""

from _f1_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

BOXES = [
    (2.2, "one protein", r"$\dfrac{300\,\mathrm{aa}}{20/\mathrm{s}} \approx 15\,\mathrm{s}$"),
    (6.0, "one genome", r"$\dfrac{4.6\times10^{6}}{2 \times 1000/\mathrm{s}} \approx 40\,\mathrm{min}$"),
    (9.8, "one cell", r"$\dfrac{10^{9}\,\mathrm{aa}}{4\times10^{4}\ \mathrm{ribosomes}} \approx 20\,\mathrm{min}$"),
]
BW, BH = 1.55, 1.5
CY = 5.6


@figure("f1-09-summary", size=(w(0.8), 2.6), aspect="auto",
        alt="A chain of three boxes left to right, joined by arrows, each a worked time from the chapter. The first"
            " box, one protein, shows a ribosome and reads 300 amino acids divided by 20 a second equals about 15"
            " seconds. The second box, one genome, shows a loop with two forks and reads 4.6 million bases divided by"
            " two forks at 1000 a second equals about 40 minutes. The third box, one cell, shows many ribosomes and"
            " reads a thousand million amino acids divided by 40,000 ribosomes equals about 20 minutes. Below the"
            " chain a single line reads time equals length over rate, and a floor bar underlines the last box to mark"
            " the shortest division time. The picture shows one rule, a length divided by a rate, worked at three"
            " sizes from one molecule to a whole cell.")
def summary(c):
    for cx, title, expr in BOXES:
        c.rounded_rect(cx - BW, CY - BH, cx + BW, CY + BH, 0.2, color="ink", width=1.1, fill="white")
        c.text((cx, CY + BH - 0.3), title, pos="center", size="footnotesize", color="mutedtext")
        c.text((cx, CY - 0.1), expr, pos="center", size="footnotesize")
    # arrows joining the boxes
    c.segment((BOXES[0][0] + BW, CY), (BOXES[1][0] - BW, CY), color="muted", width=1.0, arrow="->")
    c.segment((BOXES[1][0] + BW, CY), (BOXES[2][0] - BW, CY), color="muted", width=1.0, arrow="->")
    # the rule under the chain
    c.text(((BOXES[0][0] + BOXES[2][0]) / 2, 2.9), r"$t = N / k$", pos="center", size="footnotesize")
    # the floor bar under the last box
    cx = BOXES[2][0]
    c.rounded_rect(cx - BW, 2.0, cx + BW, 2.35, 0.1, color="ink", width=0.8, fill=tint("ink", 0.9))
    c.text((cx, 1.9), "floor: shortest division time", pos="below", size="footnotesize", color="mutedtext")
