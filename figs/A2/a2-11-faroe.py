"""A2, Chapter 11, fig:a2-11-faroe (Section 6). Measles at Tjornuvik in 1846, and the 98 old people. Data: Panum 1846. 76 is 98 times 6000/7782."""

from _a2_11 import lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40
X0, STEP = 0.20, (w(1) - 0.45) / 49


def day(d):
    """The place of a day; 1 June is day 1."""
    return X0 + (d - 1) * STEP


@figure("a2-11-faroe", size=(W, H), aspect="equal", panels=2, cols=1,
        alt="Two panels. Panel a: a time line from 1 June to 20 July 1846 for the village of Tjornuvik. A mark on 4 June for the catch of whales, a mark on 18 June for the rash on ten men, a shaded band from "
            "30 June to 4 July for the rash on nearly all others, and a mark on 2 July when Panum arrives. Panel b: two bars for 98 old people who had measles in 1781. The bar for the number expected ill without "
            "protection reaches 76. For the number found ill there is only a mark at 0.")
def faroe(a, b):
    a.view(0, W, 0, 1.42)
    b.view(0, W, 0, 1.42)
    a.caption, b.caption = "Tjørnuvík, 1846", "98 old people who had measles in 1781"
    y = 0.42
    a.polygon([(day(30), y), (day(34), y), (day(34), y + 0.42), (day(30), y + 0.42)], fill=tint("energy", 0.55), color="energy", width=0.8)
    a.arrow((X0 - 0.12, y), (W - 0.02, y), width=1.4)
    for d in range(1, 51):
        big = d in (1, 11, 21, 31, 41, 50)
        a.segment((day(d), y - (0.09 if big else 0.045)), (day(d), y), color="ink", width=1.0 if big else 0.5)
    for d, t in ((1, "1 June"), (11, "11"), (21, "21"), (31, "1 July"), (41, "11"), (50, "20")):
        say(a, day(d) + (0.10 if d == 1 else 0), y - 0.20, t)
    a.segment((day(4), y), (day(4), y + 0.42), color="ink", width=2.4)
    say(a, day(4) - 0.10, y + 0.56, "4 June: catch", pos="right")
    a.segment((day(18), y), (day(18), y + 0.72), color="energy", width=3.4)
    say(a, day(18), y + 0.84, "18 June: ten men ill")
    say(a, day(34) + 0.06, y + 0.22, "nearly all others ill", pos="right")
    a.segment((day(32), y), (day(32), y + 0.72), color="ink", width=1.4, dash="dashed")
    say(a, day(32), y + 0.84, "2 July: Panum arrives")
    a.arrow((day(4) + 0.05, y + 0.14), (day(18) - 0.05, y + 0.14), color="muted", width=1.2)
    say(a, day(11), y + 0.27, "14 days")
    a.arrow((day(18) + 0.05, y + 0.14), (day(30) - 0.03, y + 0.14), color="muted", width=1.2)
    say(a, day(24), y + 0.27, "12 to 16 days")
    # b
    x0, k, base = 1.62, 3.30 / 98, 0.40
    b.segment((x0, base), (x0 + 98 * k, base), color="ink", width=0.9)
    for n in (0, 20, 40, 60, 80, 98):
        b.segment((x0 + n * k, base - 0.05), (x0 + n * k, base), color="ink", width=0.9)
        say(b, x0 + n * k, base - 0.17, str(n))
    b.segment((x0, base), (x0, 1.36), color="ink", width=0.9)
    b.polygon([(x0, 0.96), (x0 + 76 * k, 0.96), (x0 + 76 * k, 1.24), (x0, 1.24)], fill=tint("energy", 0.55), color="energy", width=0.9)
    say(b, x0 - 0.10, 1.10, "expected ill", pos="left")
    say(b, x0 + 76 * k + 0.07, 1.10, "76", pos="right")
    b.segment((x0, 0.52), (x0, 0.80), color="energy", width=4.0)
    say(b, x0 - 0.10, 0.66, "found ill", pos="left")
    say(b, x0 + 0.09, 0.66, "0", pos="right")
