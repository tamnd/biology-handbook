"""F6, Chapter 5, fig:f6-05-table (05). Five structs before and after a sort by mass."""

from _f6_05 import code, mark, say, w
from bhb.figlib import figure

W, H = w(1), 3.05
BIRDS = [("Adelie", 181, 3750), ("Chinstrap", 192, 3500), ("Gentoo", 211, 4500), ("Adelie", 186, 3800), ("Gentoo", 230, 5700)]
AFTER = sorted(BIRDS, key=lambda b: b[2])
B, GAP, X, TALL = 0.96, 0.08, 0.085, 0.66
COLOUR = {"Adelie": "series1", "Chinstrap": "series2", "Gentoo": "series3"}


def line(c, y, birds, above):
    for i, (name, flipper, mass) in enumerate(birds):
        x = X + i * (B + GAP)
        c.rounded_rect(x, y, x + B, y + TALL, 0.06, fill="white", color="ink", width=1.1)
        mark(c, x + 0.11, y + TALL - 0.13, name)
        say(c, x + 0.19, y + TALL - 0.135, name, pos="right")
        say(c, x + B - 0.05, y + TALL - 0.335, f"{flipper} mm", pos="left")
        say(c, x + B - 0.05, y + TALL - 0.53, f"{mass} g", pos="left")
        say(c, x + B / 2, y + TALL + 0.11 if above else y - 0.11, str(i), color="muted")


@figure("f6-05-table", size=(W, H), aspect="equal",
        alt="Two rows of five boxes, each with the species, the flipper length and the mass of one penguin. Before "
            "the sort the masses are 3750, 3500, 4500, 3800, 5700. After it they are 3500, 3750, 3800, 4500, 5700. "
            "Lines join each box to its new place.")
def table(c):
    c.view(0, W, 0, H)
    say(c, X, 2.90, "the slice \\texttt{birds} before the sort", pos="right")
    top, low = 1.86, 0.44
    for i, b in enumerate(BIRDS):
        j = AFTER.index(b)
        x0, x1 = X + i * (B + GAP) + B / 2, X + j * (B + GAP) + B / 2
        c.arrow((x0, top - 0.02), (x1, low + TALL + 0.03), color=COLOUR[b[0]], width=1.5)
    line(c, top, BIRDS, True)
    line(c, low, AFTER, False)
    say(c, X, 0.13, "after \\texttt{slices.SortFunc(birds, byMass)}", pos="right")
