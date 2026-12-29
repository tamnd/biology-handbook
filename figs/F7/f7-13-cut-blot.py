"""F7, Chapter 13, fig:f7-13-cut-blot. One blot with bottle B, whole and cut (made-up numbers)."""

from _f7_13 import CODE, PALE, band, head, inch, lines, place, say
from bhb.figlib import figure

TOP = HIGH = 1.85
LANES = ((25, 100, 200, 100), (37, 300, 200, 102), (25, 0, 200, 98), (37, 1, 200, 101))


@figure(
    "f7-13-cut-blot",
    size=(5.29, 3.0),
    alt=(
        "(a) The whole sheet: a ladder and four lanes, normal cells and cells without the gene, each at 25 and 37 "
        "degrees. The band of X at 102 is weak, strong, missing, missing. A band at 60 is equal in all four lanes. "
        "Pgk1 at 45 is even. (b) Two narrow strips with the two normal lanes: X above, Pgk1 below. The band at 60 is gone."
    ))
def cut(c):
    inch(c)
    x0 = 0.42
    c.rounded_rect(x0, 0, x0 + 2.35, TOP, 0.03, fill=PALE, color="ink", width=0.9)
    for m in (150, 100, 75, 50, 37):
        y = place(m, TOP, HIGH)
        c.segment((x0 + 0.05, y), (x0 + 0.24, y), color="ink", width=1.8)
        c.text((x0 - 0.03, y), f"${m}$", pos="left", gap=1)
    xs = [x0 + 0.56 + 0.5 * k for k in range(4)]
    for x, (t, a, z, p) in zip(xs, LANES, strict=True):
        say(c, x, TOP + 0.14, f"${t}$")
        band(c, x, place(102, TOP, HIGH), a / 300, 0.4, "series1", 0.16)
        band(c, x, place(60, TOP, HIGH), 0.7, 0.4, "ink", 0.15)
        band(c, x, place(44.7, TOP, HIGH), 0.7 * p / 100, 0.4, "muted", 0.12)
    for i, words in ((0, "normal"), (2, "no gene")):
        c.segment((xs[i] - 0.2, TOP + 0.31), (xs[i + 1] + 0.2, TOP + 0.31), color="muted", width=0.8)
        say(c, (xs[i] + xs[i + 1]) / 2, TOP + 0.44, words)
    say(c, x0 - 0.1, TOP + 0.14, "°C")
    head(c, 0.0, TOP + 0.76, "(a)~the whole sheet", pos="right", gap=0)
    r = x0 + 2.4
    say(c, r, place(102, TOP, HIGH), "X", pos="right", gap=0, color="series1")
    say(c, r, place(60, TOP, HIGH), "?", pos="right", gap=0, color="series2")
    say(c, r, place(44.7, TOP, HIGH), "Pgk1", pos="right", gap=0, color="mutedtext")
    b = 3.62
    head(c, b, TOP + 0.76, "(b)~cut", pos="right", gap=0)
    for x, t in ((b + 0.28, 25), (b + 0.8, 37)):
        say(c, x, TOP + 0.14, f"${t}$")
    for m, name, col, hi in ((102, "X", "series1", 0.16), (44.7, "Pgk1", "mutedtext", 0.12)):
        y = place(m, TOP, HIGH)
        c.rounded_rect(b, y - 0.13, b + 1.08, y + 0.13, 0.01, fill=PALE, color="ink", width=0.9)
        say(c, b + 1.13, y, name, pos="right", gap=0, color=col)
        for j, x in enumerate((b + 0.28, b + 0.8)):
            band(c, x, y, (LANES[j][1] / 300 if m > 100 else 0.7), 0.4, "series1" if m > 100 else "muted", hi)
