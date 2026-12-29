"""G2, Chapter 5, fig:g2-05-summary. A gene of a bacterium at work, with everything of the chapter. Not to scale."""

import numpy as np
from _g2_05 import CODE, boxes, bubble, dna, hairpin, inch, pol, ribosome, say, sigma, thread  # noqa: F401
from bhb.figlib import figure


@figure(
    "g2-05-summary",
    size=(5.29, 3.0),
    alt=(
        "One long blue DNA with two pale boxes at the left, the promoter, and a pale field at the right, the terminator. A polymerase with dark sigma sits on the promoter. Three more polymerases stand along the gene, and their "
        "orange RNAs hang down and grow longer from left to right, with one, two and three grey ribosomes on them. Under the terminator a finished message with a hairpin at its end floats free, and one more message is broken into pieces."
    ))
def summary(c):
    inch(c)
    y, x0, x1 = 2.0, 0.25, 5.0
    boxes(c, 0.62, 0.94, y, 0.14)
    dna(c, x0, x1, y)
    pol(c, 0.88, y, 0.72, wide=1.1)
    sigma(c, 0.62, 0.94, y, h=0.09, letter=False)
    c.rounded_rect(4.3, y - 0.085, 4.6, y + 0.085, 0.015, fill="white", color="ink", width=0.8)
    for k, x in enumerate((1.85, 2.75, 3.65)):
        pol(c, x, y, 0.72)
        long = 0.55 + 0.38 * k
        f, g = (x - 0.12, y - 0.1), (x - 0.35, y - 0.12 - long)
        thread(c, [(x + 0.05, y - 0.05), f, (x - 0.26, y - 0.12 - 0.5 * long), g])
        for j in range(k + 1):
            t = 0.42 + 0.38 * j
            ribosome(c, x - 0.27 - 0.03 * j, y - 0.17 - t * 1.0, 0.52)
    c.arrow((1.3, y + 0.42), (2.6, y + 0.42), width=1.1)
    c.text((2.66, y + 0.42), "direction of reading", pos="right", gap=0)
    c.text((0.78, y - 0.32), "promoter")
    c.text((4.45, y - 0.2), "terminator")
    c.text((0.52, y + 0.4), "sigma")
    fy = 1.05
    f, g = hairpin(c, 4.85, fy, h=0.17, w=0.04)
    thread(c, [f, (4.7, fy - 0.02), (4.45, fy + 0.05), (4.1, fy - 0.02), (3.95, fy + 0.03)])
    c.path([g, g + (0.12, 0)], color="rna", width=1.8)
    c.text((4.42, fy + 0.27), "message", pos="center")
    for a, b in ((4.05, 4.2), (4.32, 4.52), (4.64, 4.75), (4.86, 5.02)):
        c.path([(a, 0.55), (b, 0.55 + 0.03 * np.sin(9 * a))], color="rna", width=1.8)
    c.arrow((4.5, 0.93), (4.5, 0.66), width=1.1)
    c.text((4.5, 0.34), "minutes later")
