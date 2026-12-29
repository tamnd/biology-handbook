"""B1, Chapter 14, fig:b1-14-two-genomes (02-harmless-cousins.md). The chromosomes of two strains of Escherichia coli, and what the longer one has in addition."""

from _b1_14 import PALE, RED, box, say, w
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

W, H = w(1), 2.70
OWN = tint("ink", 0.35)


@figure("b1-14-two-genomes", size=(W, H), aspect="equal",
        alt="Two bars side by side show the length of two chromosomes in million base pairs. K-12: 4.6 in all, of which 4.1 are shared and 0.5 are its own. The strain from Sakai: "
            "5.5 in all, of which 4.1 are shared and 1.4 are its own. Beside the second bar a block of 100 small squares stands for the 1,632 proteins that K-12 lacks. Eight "
            "squares are coloured: at least 131 proteins are thought to have a role in harm.")
def genomes(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (0, 3.2), (0, 6), box=(0.42, 0.36, 2.86, H - 0.36))
    f.axes("", "", xticks=[], yticks=range(7), grid=False, over=(0.05, 0.08))
    say(c, 0.02, H - 0.10, "million base pairs", pos="right")
    for x, name, own in ((0.85, "K-12", 0.5), (2.30, "Sakai", 1.4)):
        a, b = x - 0.44, x + 0.44
        (u0, v0), (u1, v1), (_, v2) = f(a, 0), f(b, 4.1), f(b, 4.1 + own)
        box(c, u0, v0, u1, v1, fill=PALE)
        box(c, u0, v1, u1, v2, fill=OWN)
        say(c, (u0 + u1) / 2, (v0 + v1) / 2 + 0.10, "shared")
        say(c, (u0 + u1) / 2, (v0 + v1) / 2 - 0.09, "4.1")
        if own > 1:
            say(c, (u0 + u1) / 2, (v1 + v2) / 2, "own 1.4", color="white")
        else:
            say(c, (u0 + u1) / 2, v2 + 0.11, "own 0.5")
        say(c, (u0 + u1) / 2, 0.18, name)
    d, x0, y0 = 0.142, 3.42, 0.94
    for k in range(100):
        i, j = k % 10, 9 - k // 10
        box(c, x0 + d * i, y0 + d * j, x0 + d * i + 0.118, y0 + d * j + 0.118, fill=RED if k < 8 else "white", width=0.7)
    u, v = f(2.74, 5.5)
    for (p, q), r in (((u, v), y0 + 10 * d - 0.024), (f(2.74, 4.1), y0)):
        c.path([(p, q), (x0 - 0.05, r)], color="muted", width=0.7)
    m = x0 + 5 * d - 0.012
    say(c, m, 0.72, "100 of the proteins")
    say(c, m, 0.54, "that K-12 lacks:")
    say(c, m, 0.36, "about 8 can help to harm", color="accent")
