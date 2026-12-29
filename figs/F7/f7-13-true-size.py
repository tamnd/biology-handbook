"""F7, Chapter 13, fig:f7-13-true-size. X, Pgk1 and antibodies at one scale.

The balls have the least size for their mass, R = 0.066 M^(1/3) nm (Erickson 2009): 6.2 nm across for X (102 kDa) and
4.7 nm for Pgk1 (44.7 kDa). The antibody has three lobes of 8 by 4.6 nm and is about 15 nm wide."""

from _f7_13 import CODE, SECOND, SHADE, inch, lines, lobes, say
from bhb.figlib import figure, tint

NM = 0.078
R_X, R_P = 0.066 * 102000 ** (1 / 3) * NM, 0.066 * 44700 ** (1 / 3) * NM


@figure(
    "f7-13-true-size",
    size=(5.29, 3.4),
    alt=(
        "Drawn to one scale: Pgk1, a ball of 5 nanometres, X, a ball of 6 nanometres, and an antibody, a Y with three "
        "lobes about 15 nanometres wide. On the right a pile: X, one hand of a first antibody on it, and a second "
        "antibody on the leg of the first. A bar shows 10 nanometres."
    ))
def true_size(c):
    inch(c)
    c.circle((0.35, R_P), R_P, fill=SHADE, color="ink", width=0.8)
    lines(c, (0.35, -0.24), "Pgk1|45 kDa")
    c.circle((1.12, R_X), R_X, fill="series1", color="ink", width=0.8)
    lines(c, (1.12, -0.24), "X|102 kDa")
    lobes(c, 2.25, 0.5, NM, fill=tint("ink", 0.35))
    lines(c, (2.25, -0.24), "antibody|150 kDa")
    c.segment((2.25 - 7.5 * NM, 1.5), (2.25 + 7.5 * NM, 1.5), color="muted", width=0.8)
    for s in (-1, 1):
        c.segment((2.25 + s * 7.5 * NM, 1.45), (2.25 + s * 7.5 * NM, 1.55), color="muted", width=0.8)
    say(c, 2.25, 1.64, "15 nm")
    x = 3.62
    c.circle((x, R_X), R_X, fill="series1", color="ink", width=0.8)
    hx, hy = x + 0.44, 2 * R_X + 0.33
    lobes(c, hx, hy, NM, fill=tint("ink", 0.35))
    lobes(c, hx + 0.5, hy + 1.06, NM, turn=0, fill="#B9BFC9")
    lines(c, (x, -0.24), "X with two|antibodies")
    say(c, hx + 0.27, hy + 0.14, "first", pos="right", gap=0)
    say(c, hx + 0.12, hy + 1.45, "second", pos="left", gap=0)
    c.segment((0.1, 2.3), (0.1 + 10 * NM, 2.3), color="ink", width=1.6)
    say(c, 0.1 + 5 * NM, 2.45, "10 nm")
