"""F7, Chapter 10, fig:f7-10-summary. From one gene to a picture, with the question at each step."""

from _f7_10 import BLUE, CELL, CODE, DARK, GLOW, GREEN, PALE, Worm, at, card, colony, dish, gel, head, inch, lines, ring, rod, say, spread, touch  # noqa: F401
from bhb.figlib import BACK, figure


@figure(
    "f7-10-summary",
    size=(5.29, 3.4),
    alt=(
        "Four pictures in a row, joined by arrows, each with a question below. Join: a ring with a blue piece; does it fit both ways? Grow: a dish with blue and white colonies; which colonies are right? "
        "Check: a gel with a ladder and two lanes; right gene, right way round? See: a dark field with a glowing worm; is it the protein or the label?"
    ))
def summary(c):
    inch(c, 5.29, 3.4)
    words = (("join", "Does it fit|both ways|round?"), ("grow", "Which|colonies|are right?"), ("check", "Right gene,|right way|round?"), ("see", "Is it the|protein or|the label?"))
    for k, (name, ask) in enumerate(words):
        x0 = 0.04 + 1.33 * k
        x = x0 + 0.6
        card(c, x0, 1.36, x0 + 1.2, 2.86)
        head(c, x, 3.08, name)
        lines(c, (x, 0.72), ask)
        c.arrow((x, 1.34), (x, 1.12), width=0.9)
        if k < 3:
            c.arrow((x0 + 1.2, 2.1), (x0 + 1.33, 2.1), width=1.0)
        if k == 0:
            ring(c, x, 2.08, 0.38, insert=1)
        elif k == 1:
            dish(c, x, 2.1, 0.52)
            for j, p in enumerate(spread(16, 0.4, 4, 0.15)):
                colony(c, x + p[0], 2.1 + p[1], 0.042, "blue" if j % 3 == 0 else "white")
        elif k == 2:
            gel(c, x - 0.38, 1.5, 0.76, 1.2, ([4200], [3700, 500]), names=False)
        else:
            c.rounded_rect(x0 + 0.05, 1.41, x0 + 1.15, 2.81, 0.04, fill=DARK, color=None, layer=BACK)
            touch(Worm(c, x, 2.1, 0.98, fat=0.15, fill="#2A3A33", color="#8CA396", dark=True, width=0.7), 0.028, GLOW, 0.9, edge=GLOW)
