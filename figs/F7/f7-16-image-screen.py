"""F7, Chapter 16, fig:f7-16-image-screen. Bik and co-workers: how many blots had a problem, and of what kind."""

from _f7_16 import CODE, PALE, card, head, inch, say  # noqa: F401
from bhb.figlib import figure

KINDS = [("simple copy", 230), ("moved or turned", 356), ("changed", 196)]


@figure(
    "f7-16-image-screen",
    size=(5.3, 3.0),
    alt=(
        "On the left a block of about 80 dots standing for the 20,621 papers with a western blot, checked by eye. "
        "About one dot in 25 is orange, the share with a duplication. An arrow points right to a tall orange strip, "
        "782 papers, 3.8 percent, about one in 25, with an inappropriate duplication. From the strip an arrow leads "
        "to three bars that split the 782 by kind: simple copy 230, moved or turned 356, changed 196. Counts of Bik "
        "and co-workers."
    ))
def image_screen(c):
    inch(c)
    # the whole set as a block of faint cells, about one in 25 orange
    bx, by, bs = 0.1, -0.5, 1.25
    c.rounded_rect(bx, by, bx + bs, by + bs, 0.03, fill=PALE, color="muted", width=0.9)
    for r in range(9):
        for k in range(9):
            on = (r * 9 + k) % 25 == 0
            c.circle((bx + 0.11 + 0.1325 * k, by + 0.11 + 0.1325 * r), 0.028, fill="series2" if on else "white", color="muted", width=0.5)
    say(c, bx + bs / 2, by + bs + 0.2, r"\textbf{20,621 papers}")
    say(c, bx + bs / 2, by - 0.18, "checked by eye;")
    say(c, bx + bs / 2, by - 0.36, "orange = a duplication")
    # arrow to the slice
    ay = by + bs / 2
    c.arrow((bx + bs + 0.08, ay), (bx + bs + 0.62, ay), width=1.3)
    # the slice: 782 papers with a problem
    sx = bx + bs + 0.72
    c.rounded_rect(sx, by + 0.15, sx + 0.28, by + bs - 0.15, 0.02, fill="series2", color=None)
    say(c, sx + 0.14, by + bs - 0.05, r"\textbf{782}", pos="above", gap=1)
    say(c, sx + 0.14, by + 0.12, "3.8 percent, 1 in 25", pos="below", gap=1)
    # the three kinds of the 782
    hx, hw = 3.7, 1.3
    head(c, hx + 0.5, 1.0, "of the 782, by kind")
    c.arrow((sx + 0.28, by + bs - 0.2), (hx - 0.1, 0.92), color="muted", width=1.1)
    for i, (name, val) in enumerate(KINDS):
        y = 0.55 - i * 0.4
        c.rounded_rect(hx, y - 0.14, hx + hw * val / 400, y + 0.14, 0.02, fill="series2", color=None)
        say(c, hx - 0.1, y, name, pos="left")
        say(c, hx + hw * val / 400 + 0.08, y, str(val), pos="right", gap=0)
