"""G1, Chapter 15, fig:opening-plate. A red-by-white wheat cross over three generations: two pure parents, a uniform
medium-red first generation, and a graded second generation that steps from dark red to white in the ratio one to
four to six to four to one.
"""

from _g1_15 import CODE, shade, wheat_ear, w  # noqa: F401
from bhb.figlib import figure

# the sixteen second-generation grains, grouped by shade: counts 1, 4, 6, 4, 1 from dark to white
FRACS = [1.0, 0.75, 0.5, 0.25, 0.0]
COUNTS = [1, 4, 6, 4, 1]


@figure("g1-15-opening-plate", size=(w(1), 3.4), aspect="equal",
        alt="Three rows of wheat ears joined by lines that run from parents down to offspring. The top row has two"
            " parents: on the left a dark-red ear, on the right a white ear, with a cross sign between them. The middle"
            " row is the first generation, three ears, every one the same medium red, halfway between dark red and"
            " white. The bottom row is the second generation, a run of ears whose colour steps down from dark red"
            " through medium red and pale red to white, with more ears in the middle shades than at the dark and white"
            " ends. Labels read dark red, white, all medium red, and one dark to four to six to four to one white.")
def opening_plate(c):
    s = 0.85
    # top row: the two pure parents
    wheat_ear(c, 3.5, 4.1, 1.0, s=s)
    wheat_ear(c, 6.5, 4.1, 0.0, s=s)
    c.text((5.0, 4.7), "\u00d7", pos="center", size="large", math=False)
    c.text((3.0, 4.7), "dark red", pos="left", size="footnotesize", color="mutedtext")
    c.text((7.0, 4.7), "white", pos="right", size="footnotesize", color="mutedtext")

    # parents down to the first generation, stopping above the middle ear
    c.segment((5.0, 4.35), (5.0, 3.45), color="muted", width=1.0)

    # middle row: the first generation, all medium red
    for x in (3.8, 5.0, 6.2):
        wheat_ear(c, x, 2.15, 0.5, s=s)
    c.text((6.7, 2.75), "all medium red", pos="right", size="footnotesize", color="mutedtext")

    # first generation down to the second generation, starting below the middle ear
    c.segment((5.0, 2.0), (5.0, 1.55), color="muted", width=1.0)
    c.segment((0.2, 1.55), (9.8, 1.55), color="muted", width=0.8)

    # bottom row: the graded second generation, sixteen ears, more in the middle shades
    grains = [f for f, n in zip(FRACS, COUNTS) for _ in range(n)]
    for k, frac in enumerate(grains):
        x = 0.2 + 9.6 * k / (len(grains) - 1)
        c.segment((x, 1.55), (x, 1.32), color="muted", width=0.6)
        wheat_ear(c, x, 0.1, frac, s=s)
    c.text((0.2, 0.0), "dark", pos="below", size="footnotesize", color="mutedtext")
    c.text((9.8, 0.0), "white", pos="below", size="footnotesize", color="mutedtext")
    c.text((5.0, 0.0), "1 dark : 4 : 6 : 4 : 1 white", pos="below", size="footnotesize", math=False)
