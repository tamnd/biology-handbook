"""F6, Chapter 15, fig:f6-15-reading-rows (04-one-slope-or-three.md). A row of the table is the base or a difference from it."""

from _f6_15 import HUE, KINDS, STONE, code, mark, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
BASE, MORE = 32.832, {"Adelie": 0.0, "Chinstrap": 1.742, "Gentoo": 21.791}
SUM = {k: round(10 * (BASE + v)) for k, v in MORE.items()}
assert SUM == {"Adelie": 328, "Chinstrap": 346, "Gentoo": 546}


@figure("f6-15-reading-rows", size=(W, H), aspect="equal",
        alt="Three bars show how much heavier a bird is, on the mean, when its flipper is 10 mm longer. Each bar begins with "
            "the same grey piece of 328 g, the row flipper of the table. The Adelie bar ends there. The Chinstrap bar has a "
            "thin piece of 17 g more, and the sum is 346 g. The Gentoo bar has a long piece of 218 g more, and the sum is "
            "546 g.")
def reading_rows(c):
    c.view(0, W, 0, H)
    x0, k = 0.98, 3.30 / 546
    say(c, x0 + 1.70, 2.60, "10 mm more flipper: how many g more?")
    for i, kind in enumerate(KINDS):
        y = 1.72 - 0.56 * i
        mark(c, 0.10, y + 0.15, kind, 0.070, width=1.0)
        say(c, 0.20, y + 0.15, kind, pos="right")
        a = x0 + 10 * BASE * k
        rect(c, x0, y, a, y + 0.30, fill=STONE)
        b = a + 10 * MORE[kind] * k
        if MORE[kind]:
            rect(c, a, y, b, y + 0.30, fill=tint(HUE[kind], 0.35))
        say(c, b + 0.08, y + 0.15, rf"\textbf{{{SUM[kind]} g}}", pos="right")
    say(c, x0 + 5 * BASE * k, 1.87, "328")
    say(c, x0 + 5 * BASE * k, 1.31, "328")
    say(c, x0 + 5 * BASE * k, 0.75, "328")
    say(c, x0 + 10 * BASE * k + 5 * MORE["Gentoo"] * k, 0.75, "+ 218")
    code(c, x0 + 5 * BASE * k, 0.36, "flipper")
    c.segment((x0, 0.50), (x0 + 10 * BASE * k - 0.03, 0.50), color="ink", width=1.0)
    c.segment((x0 + 10 * BASE * k + 0.03, 0.50), (x0 + 3.30, 0.50), color=HUE["Gentoo"], width=1.6)
    code(c, x0 + 10 * BASE * k + 5 * MORE["Gentoo"] * k + 0.30, 0.36, "flipper:speciesGentoo")
    say(c, W / 2, 0.10, "the names of the rows")
