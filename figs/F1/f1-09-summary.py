"""F1, Chapter 9, fig:summary. The chapter in one picture: one rule, t = N / k, worked at three sizes, from one
protein to one genome to one whole cell. The floor bar under the last box marks the shortest division time.
"""

import math

from _f1_09 import CODE, ribosome, w  # noqa: F401
from bhb.figlib import figure


BOXES = [(0.66, "one protein", r"$\dfrac{300\,\mathrm{aa}}{20/\mathrm{s}}$", r"$\approx 15\,\mathrm{s}$"),
         (2.11, "one genome", r"$\dfrac{4.6\times10^{6}}{2 \times 1000/\mathrm{s}}$", r"$\approx 40\,\mathrm{min}$"),
         (3.56, "one cell", r"$\dfrac{10^{9}\,\mathrm{aa}}{4\times10^{4}\ \mathrm{ribosomes}}$",
          r"$\approx 20\,\mathrm{min}$")]


@figure("f1-09-summary", size=(w(0.8), 2.45), aspect="equal",
        alt="A chain of three boxes left to right, joined by arrows, each a worked time from the chapter. The first"
            " box, one protein, shows a ribosome and reads 300 amino acids divided by 20 a second equals about 15"
            " seconds. The second box, one genome, shows a loop with two forks and reads 4.6 million bases divided by"
            " two forks at 1000 a second equals about 40 minutes. The third box, one cell, shows many ribosomes and"
            " reads a thousand million amino acids divided by 40,000 ribosomes equals about 20 minutes. Below the"
            " chain a single line reads time equals length over rate, and a floor bar underlines the last box to mark"
            " the shortest division time. The picture shows one rule, a length divided by a rate, worked at three"
            " sizes from one molecule to a whole cell.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, share, answer in BOXES:
        c.rounded_rect(x - 0.62, 0.68, x + 0.62, 2.4, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 2.26), "\\strut " + title, pos="center", size="footnotesize", color="mutedtext")
        c.text((x, 1.24), share, pos="center", size="footnotesize")
        c.text((x, 0.86), answer, pos="center", size="footnotesize")
    c.segment((1.29, 1.5), (1.48, 1.5), color="ink", width=1.0, arrow="->")
    c.segment((2.74, 1.5), (2.93, 1.5), color="ink", width=1.0, arrow="->")
    # one ribosome; a loop that two forks copy; many ribosomes
    ribosome(c, 0.66, 1.8, 0.16, fill="light")
    c.circle((2.11, 1.83), 0.2, color="muted", width=1.0)
    for side in (-1, 1):
        for r in (0.18, 0.22):
            c.arc((2.11, 1.83), r, min(90, 90 + side * 75), max(90, 90 + side * 75), color="ink", width=1.0)
        a = math.radians(90 + side * 75)
        c.point((2.11 + 0.2 * math.cos(a), 1.83 + 0.2 * math.sin(a)), r=1.8)
    for i in range(6):
        for j in range(2):
            ribosome(c, 3.56 + 0.17 * (i - 2.5), 1.7 + 0.2 * j, 0.055, fill="light")
    # the rule under the chain, and the floor bar under the last box
    c.text((1.38, 0.36), r"$t = N / k$", pos="center")
    c.segment((2.94, 0.58), (4.18, 0.58), color="ink", width=2.4)
    c.text((3.56, 0.4), "\\strut floor: the shortest", pos="center", size="footnotesize", color="mutedtext")
    c.text((3.56, 0.22), "\\strut division time", pos="center", size="footnotesize", color="mutedtext")
