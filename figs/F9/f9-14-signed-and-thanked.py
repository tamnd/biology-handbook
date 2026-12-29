"""F9, Chapter 14, fig:f9-14-signed-and-thanked. Women among 100 authors and among 100 thanked programmers, from @dung2019."""

from _f9_14 import CODE, rect, scale, w, words  # noqa: F401
from bhb.figlib import figure, tint

# (women, all names with a clear entry), two periods, authors and thanked programmers
ROWS = [("1970 to 1979", "authors", 38, 540), ("1970 to 1979", "thanked", 17, 29),
        ("1980 to 1990", "authors", 42, 538), ("1980 to 1990", "thanked", 2, 15)]
SHARE = [round(100 * k / n) for _, _, k, n in ROWS]
assert SHARE == [7, 59, 8, 13]
at = scale(5.3, 11.9, 0, 100)


@figure("f9-14-signed-and-thanked", size=(w(0.95), 2.75), aspect="equal",
        alt="Two pairs of horizontal bars, each for 100 names. Women, in colour, are 7 of 100 authors and 59 of "
            "100 people thanked in 1970 to 1979, and 8 and 13 in 1980 to 1990. At the right stand the numbers of "
            "names: 540, 29, 538 and 15.")
def signed(c):
    c.view(0, 15.06, 0, 8.25)
    for v in (0, 25, 50, 75, 100):
        c.segment((at(v), 1.45), (at(v), 7.75), color="light", width=0.8)
        words(c, at(v), 1.0, [str(v)])
    words(c, at(50), 0.35, ["women among 100 names"], color="ink")
    words(c, 13.6, 8.0, ["names"], color="mutedtext")
    ys = [7.0, 5.75, 3.7, 2.45]
    for (period, kind, _, n), s, y in zip(ROWS, SHARE, ys):
        rect(c, at(0), y - 0.42, at(100), y + 0.42, fill=tint("muted", 0.82), color="muted", width=0.8)
        rect(c, at(0), y - 0.42, at(s), y + 0.42, fill="accent", color="accent", width=0.8)
        words(c, at(s) + 0.5, y, [str(s)], color="ink")
        words(c, 3.95, y, [kind], color="ink")
        words(c, 13.6, y, [str(n)])
    for y, label in ((6.37, "1970 to 1979"), (3.07, "1980 to 1990")):
        a, b = label.split(" to ")
        words(c, 1.25, y, [a + " to", b], color="ink")
