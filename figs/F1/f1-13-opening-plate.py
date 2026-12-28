"""F1, Chapter 13, fig:opening-plate. An onion carries about five times more DNA than a human and about three
times as many genes, yet is not more complex, so the amount of DNA in a genome does not measure complexity. Genome
sizes from Gregory [gregory2005]; human gene count from the human genome consortium [ihgsc2001]; onion gene count
from Cho and colleagues [cho2025].
"""

from _f1_13 import CODE, onion, w  # noqa: F401
from _f1_shapes import person
from bhb.figlib import figure


@figure("f1-13-opening-plate", size=(w(1), 2.5), aspect="equal",
        alt="On the left a human figure with a label that reads about 3.2 billion base pairs, about 20000"
            " genes. On the right a single onion, drawn larger, with a label that reads about 16 billion base"
            " pairs, about five times more DNA. A large question between them reads which one is more complex?"
            " Below the two, a bar for the human and a bar for the onion show the onion bar about five times"
            " longer, and below them one dot for the human and three dots for the onion show that the onion has"
            " about three times as many genes. The picture shows that the onion carries about five times more DNA than"
            " a person yet is not five times more complex, so the amount of DNA in a genome does not measure how complex a living thing is.")
def opening_plate(c):
    # the unit of the canvas is one inch; the two owners
    person(c, 0.75, 1.68, 0.72)
    onion(c, 4.5, 2.05, 0.75)
    for x, lines in ((0.75, ("human", "about 3.2 billion bp", "about 20000 genes")),
                     (4.5, ("onion", "about 16 billion bp", "about 5 times more DNA"))):
        for k, words in enumerate(lines):
            c.text((x, 1.5 - 0.18 * k), "\\strut " + words, pos="center", size="footnotesize",
                   color="mutedtext" if k else "ink")
    c.text((2.65, 2.05), "\\strut which one is more complex?", pos="center", size="footnotesize")
    # the two measures below: the amount of DNA as bars, the gene counts as dots
    c.text((0.05, 0.67), "\\strut DNA", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.rounded_rect(0.75, 0.72, 1.45, 0.88, 0.03, color="ink", width=1.0, fill="white")
    c.text((1.55, 0.8), "\\strut human", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.rounded_rect(0.75, 0.46, 4.25, 0.62, 0.03, color="ink", width=1.0, fill="ink")
    c.text((4.35, 0.54), "\\strut onion", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.text((0.05, 0.18), "\\strut genes", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.point((0.83, 0.18), color="ink", r=2.6, hollow=True)
    c.text((0.95, 0.18), "\\strut human", pos="right", size="footnotesize", color="mutedtext", gap=0)
    for k in range(3):
        c.point((1.75 + 0.17 * k, 0.18), color="ink", r=2.6)
    c.text((2.21, 0.18), "\\strut onion, about 3 times as many", pos="right", size="footnotesize", color="mutedtext", gap=0)
