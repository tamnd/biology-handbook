"""F6, Chapter 14, fig:f6-14-indent (section 2). One line further in, and the walk ends at the first letter."""

from _f6_14 import GLASS, HOLE, box, code, say, w
from bhb.figlib import figure

W, H = w(1), 2.75
DNA = "ATGCGC"
COUNT = [0, 0, 1, 2, 3, 4]


@figure("f6-14-indent", size=(W, H), aspect="equal",
        alt="Two walks along the letters A, T, G, C, G, C. In the upper one the return stands after the loop: the count "
            "goes 0, 0, 1, 2, 3, 4, and the result is 4/6. In the lower one the return stands in the loop: the "
            "walk ends at the first letter with the count 0, and the result is 0/6.")
def indent(c):
    c.view(0, W, 0, H)
    n = 0
    for letter, want in zip(DNA, COUNT):
        n += letter in "GC"
        assert n == want
    for top, title, steps, result, value in ((2.55, "(a)~return after the loop", 6, "4/6", "0.67"), (1.18, "(b)~return inside the loop", 1, "0/6", "0.0")):
        say(c, 0.05, top, title, pos="right")
        say(c, 0.62, top - 0.42, "letter", pos="left")
        code(c, 0.62, top - 0.86, "count", pos="left")
        for i, letter in enumerate(DNA):
            x = 0.76 + 0.46 * i
            seen = i < steps
            box(c, x, top - 0.57, 0.34, 0.30, letter, fill="white" if seen else GLASS, color="ink" if seen else "light", ink="ink" if seen else "muted")
            if seen:
                box(c, x, top - 1.01, 0.34, 0.30, str(COUNT[i]), fill=HOLE)
                if i + 1 < steps:
                    c.segment((x + 0.35, top - 0.42), (x + 0.45, top - 0.42), color="ink", width=1.4)
        end = 0.76 + 0.46 * (steps - 1) + 0.40
        c.arrow((end, top - 0.86), (3.80, top - 0.86), width=1.2)
        code(c, 3.90, top - 0.86, result + " = " + value, pos="right")
