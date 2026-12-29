"""P1, Chapter 9, fig:p1-09-two-basins (06-when-fertilizer-reaches-the-lake.md). Lake 226 from above, with the curtain of 1973; a simplified outline after the text of Schindler (1974)."""

from _p1_09 import GREEN, WATER, halves, say, two_basins, w
from bhb.figlib import figure

W, H = w(1), 3.0


@figure("p1-09-two-basins", size=(W, H), aspect="equal",
        alt="A lake seen from above with two basins and a curtain across its narrow place. The right basin is green and has three arrows with the letters C, N and P. The left "
            "basin is blue and has two arrows with the letters C and N.")
def two(c):
    c.view(0, W, 0, H)
    x, y, s = W / 2, 1.38, 1.95
    p = two_basins(x, y, s)
    a, b = halves(p, x)
    c.polygon(a, fill=WATER, color=None)
    c.polygon(b, fill=GREEN, color=None)
    c.polygon(p, color="ink", width=1.1)
    c.path([(x, y - 0.44), (x, y + 0.44)], color="ink", width=2.6)
    say(c, x, y + 0.58, "curtain")
    for m, letters in ((-1, "CN"), (1, "CNP")):
        for k, t in enumerate(letters):
            u = x + m * 1.10 + 0.36 * (k - (len(letters) - 1) / 2)
            c.arrow((u, y + 1.30), (u, y + 0.92), color="accent" if t == "P" else "ink", width=2.2 if t == "P" else 1.4)
            c.text((u, y + 1.44), r"\strut\textbf{" + t + "}")
    say(c, x - 1.05, y, "clear")
    say(c, x + 1.05, y, "green", color="white")
    say(c, x - 1.05, 0.12, "south-west basin")
    say(c, x + 1.05, 0.12, "north-east basin")
