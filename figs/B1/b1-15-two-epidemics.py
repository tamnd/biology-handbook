"""B1, Chapter 15, fig:b1-15-two-epidemics (section 5). Three example lives and the measles epidemics of 1781 and 1846 on the Faroe Islands, after Panum."""

from _b1_15 import PALE, head, say, w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 2.45


@figure("b1-15-two-epidemics", size=(W, H), aspect="equal",
        alt="A time axis from 1770 to 1850 with two shaded bars at 1781 and 1846, marked measles. Three horizontal lines are three lives. The first begins in 1772, has a filled "
            "dot at 1781 for ill, and passes 1846 with an open ring for stayed well. The second begins in 1775, passes 1781 without a mark, and has a filled dot at 1846. The "
            "third begins in 1820 and has a filled dot at 1846.")
def lives(c):
    c.view(0, W, 0, H)
    f = ph.Frame(c, (1770, 1850), (0, 4), box=(0.15, 0.40, W - 0.35, 2.05))
    for year in (1781, 1846):
        x = f(year, 0)[0]
        c.polygon([(x - 0.10, f(0, 0)[1]), (x + 0.10, f(0, 0)[1]), (x + 0.10, f(0, 4)[1]), (x - 0.10, f(0, 4)[1])], fill=PALE, color=None)
        head(c, x, f(0, 4)[1] + 0.24, "measles")
        say(c, x, f(0, 4)[1] + 0.08, str(year))
    c.arrow(f(1770, 0), f(1850, 0) + (0.14, 0), color="ink", width=1.0)
    for year in range(1770, 1851, 20):
        c.tick(f(year, 0), (0, 1))
        say(c, f(year, 0)[0], 0.22, str(year), size="footnotesize")
    lives = [(1772, 3.15, "ill as a child, well in old age", True, False), (1775, 2.0, "spared as a child, ill in old age", False, True), (1820, 0.85, "ill at 26", None, True)]
    for born, y, words, first, second in lives:
        c.path([f(born, y), f(1849, y)], color="ink", width=2.0)
        c.path([f(born, y) - (0, 0.06), f(born, y) + (0, 0.06)], color="ink", width=2.0)
        if first:
            c.circle(f(1781, y), 0.065, fill="ink", color="ink", width=1.0)
        c.circle(f(1846, y), 0.065, fill="ink" if second else "white", color="ink", width=1.4)
        x = 1813 if born < 1800 else 1833
        say(c, *(f(x, y) + (0, 0.15)), words)
