"""F1, Chapter 13, fig:opening-plate. An onion carries about five times more DNA than a human but about the same

number of genes, so the amount of DNA in a genome does not measure complexity. Genome sizes from Gregory
[gregory2005]; human gene count from the human genome consortium [ihgsc2001].
"""

from _f1_13 import CODE, onion, person, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-13-opening-plate", size=(w(1), 2.7), aspect="auto",
        alt="On the left a human figure labelled about 3.2 billion base pairs, about 20000 genes. On the right a"
            " larger onion labelled about 16 billion base pairs, about five times more DNA. A large question"
            " between them reads which one is more complex. Below, a short bar for the human and a bar about five"
            " times longer for the onion show the DNA amounts, while two small dots of similar height show the"
            " gene counts close together. The picture shows the onion carries about five times more DNA than a"
            " person yet is not more complex, so the amount of DNA does not measure complexity.")
def opening_plate(c):
    # The two owners.
    person(c, 2.0, 4.6, s=0.7)
    c.text((2.0, 3.3), "human", pos="below", size="footnotesize")
    c.text((2.0, 2.9), "~3.2 billion bp", pos="below", size="footnotesize", color="mutedtext")
    c.text((2.0, 2.5), "~20000 genes", pos="below", size="footnotesize", color="mutedtext")

    onion(c, 11.0, 4.5, s=0.85)
    c.text((11.0, 3.3), "onion", pos="below", size="footnotesize")
    c.text((11.0, 2.9), "~16 billion bp", pos="below", size="footnotesize", color="mutedtext")
    c.text((11.0, 2.5), "~5x more DNA", pos="below", size="footnotesize", color="mutedtext")

    c.text((6.5, 5.0), "which one is more complex?", pos="center", size="footnotesize")

    # The two measures below: DNA amount as bars, gene count as dots.
    yb = 1.3
    c.text((0.6, yb + 0.35), "DNA", pos="right", size="footnotesize", color="mutedtext")
    c.rounded_rect(2.4, yb + 0.15, 4.0, yb + 0.55, 0.06, color="ink", width=1.0, fill="white")
    c.text((4.1, yb + 0.35), "human", pos="right", size="footnotesize", color="mutedtext")
    c.rounded_rect(2.4, yb - 0.4, 10.4, yb, 0.06, color="ink", width=1.0, fill="ink")
    c.text((10.5, yb - 0.2), "onion", pos="right", size="footnotesize", color="mutedtext")
    c.text((0.6, yb - 0.95), "genes", pos="right", size="footnotesize", color="mutedtext")
    c.point((2.9, yb - 0.95), color="ink", r=2.2)
    c.point((3.6, yb - 0.95), color="ink", r=2.2)
    c.text((4.1, yb - 0.95), "about the same for both", pos="right", size="footnotesize", color="mutedtext")
