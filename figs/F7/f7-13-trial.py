"""F7, Chapter 13, fig:f7-13-trial. Share of 614 antibodies that passed on cells with and without the gene (Ayoubi 2023)."""

from _f7_13 import CODE, SHADE, box, frame, inch, lines, say
from bhb.figlib import figure, tint

GROUPS = [("on a blot", (27, 41, 67)), ("pulling out", (39, 32, 54)), ("in a stain", (22, 31, 48))]
FILLS = (SHADE, tint("series1", 0.5), "series1")


@figure(
    "f7-13-trial",
    size=(5.29, 2.9),
    alt=(
        "Three groups of three bars, in percent that passed. On a blot 27, 41 and 67. Pulling out 39, 32 and 54. In a "
        "stain 22, 31 and 48. The first bar of each group is for mixtures, the second for one cell line, the third for "
        "a known gene."
    ))
def trial(c):
    inch(c)
    at = frame(c, 0.42, 0, 4.7, 1.75, (0, 3), (0, 80), yticks=(0, 20, 40, 60, 80), yform=lambda v: f"${v}$")
    for g, (name, shares) in enumerate(GROUPS):
        x = at(g + 0.5, 0)[0]
        for k, s in enumerate(shares):
            u = x + 0.4 * (k - 1)
            box(c, u - 0.17, 0, u + 0.17, at(0, s)[1], fill=FILLS[k], color="ink", width=0.7)
            c.text((u, at(0, s)[1] + 0.1), f"${s}$")
        say(c, x, -0.18, name)
    say(c, 0.42, 1.95, "percent that passed", pos="right", gap=0)
    for x, f, words in ((0.42, FILLS[0], "mixture"), (1.62, FILLS[1], "one cell line"), (3.3, FILLS[2], "known gene")):
        box(c, x, -0.62, x + 0.16, -0.46, fill=f, color="ink", width=0.7)
        say(c, x + 0.21, -0.54, words, pos="right", gap=0)
