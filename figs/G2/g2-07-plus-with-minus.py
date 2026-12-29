"""G2, Chapter 7, fig:g2-07-plus-with-minus. The table of 1961 that pairs a plus with a minus."""

from _g2_07 import CODE, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

PLUS = (41, 0, 40, 42, 58, 63, 38)
# W: growth, -: no growth, a full stop: no result in the paper
ROWS = ((1, "WWW.W.W"), (86, ".WWWWW."), (9, "-WWWW.W"), (82, "-.WWWW."), (21, "-W..W.W"), (88, "--..WW."), (87, "----..W"))
DX, DY = 0.42, 0.28


def sign(c, x, y, kind):
    if kind == "W":
        c.circle((x, y), 0.082, fill="series1", color="series1")
    elif kind == "-":
        c.rounded_rect(x - 0.075, y - 0.075, x + 0.075, y + 0.075, 0.005, fill="white", color="ink", width=1.4)
    else:
        c.circle((x, y), 0.016, fill="muted", color="muted")


@figure(
    "g2-07-plus-with-minus",
    size=(5.29, 2.75),
    alt=(
        "A table of seven columns with plus mutants, FC 41, 0, 40, 42, 58, 63 and 38, and seven rows with minus mutants, FC "
        "1, 86, 9, 82, 21, 88 and 87. Twenty-five places have a filled blue circle for growth. Nine places have an open "
        "square for no growth: four in the row FC 87, two in FC 88, and one each in FC 9, FC 82 and FC 21. These nine lie "
        "toward the lower left. Fifteen places have a small dot because the paper gives no result."
    ))
def plus_with_minus(c):
    inch(c)
    x0 = 1.27
    say(c, x0 + 3 * DX, 0.68, "plus mutants")
    for k, n in enumerate(PLUS):
        say(c, x0 + k * DX, 0.38, f"FC\u00a0{n}")
    c.segment((x0 - 0.28, 0.23), (x0 + 6 * DX + 0.24, 0.23), color="muted", width=0.8)
    c.segment((x0 - 0.28, 0.23), (x0 - 0.28, -6 * DY - 0.16), color="muted", width=0.8)
    lines(c, (-0.02, -3 * DY), "minus|mutants", pos="right", align="left", gap=0)
    for i, (n, row) in enumerate(ROWS):
        say(c, x0 - 0.3, -i * DY, f"FC\u00a0{n}", pos="left")
        for k, kind in enumerate(row):
            sign(c, x0 + k * DX, -i * DY, kind)
    for i, (kind, words) in enumerate((("W", "growth"), ("-", "no growth"), (".", "no result"))):
        y = -(1.5 + 1.5 * i) * DY
        sign(c, 4.36, y, kind)
        say(c, 4.48, y, words, pos="right")
