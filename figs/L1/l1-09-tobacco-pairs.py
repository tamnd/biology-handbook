"""L1, Chapter 9, fig:l1-09-tobacco-pairs (05-thorns-and-bitter-leaves.md). Seeds of the treated plant minus seeds of its neighbour in 228 pairs."""

from _l1_09 import CODE, lines, rect, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.95), 2.35
X0, PER = 2.72, 0.70 / 1000          # the page place of zero, and inches for one seed


@figure("l1-09-tobacco-pairs", size=(W, H), aspect="equal",
        alt="Three horizontal bars on a scale of seeds from minus 2,000 to plus 3,000. The scale gives seeds of the treated plant minus seeds of its neighbour. Neither plant attacked, 43 pairs: minus"
            " 1,476. Both plants attacked, 160 pairs: plus 537. Only the neighbour attacked, 25 pairs: plus 2,848.")
def tobacco_pairs(c):
    c.view(0, W, 0, H)
    base = 0.52
    c.segment((X0 - 2000 * PER, base), (X0 + 3000 * PER, base), color="ink", width=0.8)
    for v, one in ((-2000, "$-2{,}000$"), (-1000, "$-1{,}000$"), (0, "0"), (1000, "1,000"), (2000, "2,000"), (3000, "3,000")):
        c.segment((X0 + v * PER, base), (X0 + v * PER, base - 0.05), color="ink", width=0.8)
        say(c, X0 + v * PER - (0.04 if v < 0 else 0), base - 0.16, one)
    say(c, X0 + 500 * PER, 0.13, "seeds of the treated plant minus seeds of its neighbour", color="mutedtext")
    for k, (v, one, pairs, name) in enumerate(((-1476, "$-1{,}476$", 43, "neither attacked"), (537, "$+537$", 160, "both attacked"), (2848, "$+2{,}848$", 25, "only the neighbour attacked"))):
        y = 2.05 - 0.55 * k
        x = X0 + v * PER
        rect(c, min(X0, x), y - 0.15, max(X0, x), y + 0.15, fill="accent" if v > 0 else "white", color="ink", width=0.9)
        if k == 0:
            lines(c, X0 + 0.08, y + 0.075, [name, f"{pairs} pairs"], pos="right", gap=0)
        elif k == 1:
            lines(c, X0 - 0.08, y + 0.075, [name, f"{pairs} pairs"], pos="left", gap=0)
        else:
            lines(c, X0 - 0.08, y + 0.075, [name, f"{pairs} pairs"], pos="left", gap=0)
        if k == 2:
            say(c, x - 0.10, y, one, pos="left", gap=0, color="white")
        elif k == 1:
            say(c, x + 0.07, y, one, pos="right", gap=0)
        else:
            say(c, (x + X0) / 2, y, one)
    c.segment((X0, base), (X0, 2.28), color="ink", width=0.8)
