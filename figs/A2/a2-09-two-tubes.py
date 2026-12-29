"""A2, Chapter 9, fig:a2-09-two-tubes (section 1). All the blood of the reference woman and man (ICRP 89), in tubes of one width."""

from _a2_09 import PLASMA, head, lead, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
S, Y = 0.49, 0.52                 # inches for a litre, and the floor


@figure("a2-09-two-tubes", size=(W, H), aspect="equal",
        alt="Two tubes of equal width stand side by side on one scale in litres. The left tube is the reference woman, 3.9 litres: 2.4 litres of clear yellow plasma above "
            "1.5 litres of dark red cells. The right tube is the reference man, 5.3 litres: 3.0 litres of plasma above 2.3 litres of red cells. A thin pale line of white "
            "cells and platelets lies between the layers in both tubes.")
def tubes(c):
    c.view(0, W, 0, H)
    c.segment((0.55, Y), (W - 0.05, Y), color="ink", width=1.2)
    c.arrow((0.55, Y), (0.55, Y + 5.75 * S), color="ink", width=0.9)
    for k in range(6):
        c.segment((0.50, Y + k * S), (0.60, Y + k * S), color="ink", width=0.9)
        say(c, 0.46, Y + k * S, str(k), pos="left")
        if k:
            c.segment((0.60, Y + k * S), (4.55, Y + k * S), color="light", width=0.6)
    say(c, 0.05, Y + 6.05 * S, "litres", pos="right")
    for x, cells, plasma, name, total in ((1.02, 1.5, 2.4, "reference woman", "3.9 litres"), (3.18, 2.3, 3.0, "reference man", "5.3 litres")):
        a, b = Y + cells * S, Y + (cells + plasma) * S
        c.polygon([(x, Y), (x + 0.72, Y), (x + 0.72, a), (x, a)], fill=tint("energy", 0.10), color=None)
        c.polygon([(x, a), (x + 0.72, a), (x + 0.72, b), (x, b)], fill=PLASMA, color=None)
        c.polygon([(x, a - 0.02), (x + 0.72, a - 0.02), (x + 0.72, a + 0.03), (x, a + 0.03)], fill="white", color="ink", width=0.5)
        c.path([(x, b + 0.16), (x, Y), (x + 0.72, Y), (x + 0.72, b + 0.16)], color="ink", width=1.2)
        for lo, hi, one, two in ((a, b, "plasma", f"{plasma:.1f} L"), (Y, a, "red cells", f"{cells:.1f} L")):
            m = (lo + hi) / 2
            c.rounded_rect(x + 0.80, m - 0.19, x + 1.62, m + 0.19, 0.03, fill="white", color=None)
            say(c, x + 0.84, m + 0.085, one, pos="right")
            say(c, x + 0.84, m - 0.085, two, pos="right")
        head(c, x + 0.36, 0.33, name)
        say(c, x + 0.36, 0.13, total)
    lead(c, (3.86, Y + 2.3 * S + 0.005), (4.60, Y + 2.72 * S))
    say(c, 4.62, Y + 2.72 * S, "pale line", pos="right")
