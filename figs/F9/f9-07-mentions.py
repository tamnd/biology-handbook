"""F9, Chapter 7, fig:f9-07-mentions. Printed mentions of the paper of 1866 before 1900. Equal steps for equal years."""

from _f9_07 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure

ABOVE = [(1866, ["the paper"], 1, "ink"), (1869, ["Hoffmann"], 2, "muted"),
         (1874, ["Schmalhausen", "understood", "the ratios"], 1, "accent"), (1881, ["Focke and", "Britannica"], 1, "muted"),
         (1892, ["Bailey"], 1, "muted"), (1900, ["three", "papers"], 1, "ink")]


def px(year):
    return 1.0 + (year - 1865) * 13.6 / 35


@figure("f9-07-mentions", size=(w(1), 2.45), aspect="equal",
        alt=("A time line from 1865 to 1900. Dots: 1866 the paper, 1869 Hoffmann, 1874 Schmalhausen (red, "
             "understood the ratios), 1881 Focke and Britannica, 1892 Bailey, 1900 three papers. Below the "
             "line: a grey bar from 1866 to 1873, letters to Nägeli, and a mark at 1884, Mendel dies."))
def mentions(c):
    c.view(0, 15.87, 0, 7.35)
    y = 3.1
    c.segment((px(1865), y), (px(1900), y), color="ink", width=1.2)
    for yr in range(1865, 1901):
        c.segment((px(yr), y), (px(yr), y - (0.22 if yr % 5 == 0 else 0.1)), color="ink", width=0.8)
        if yr % 5 == 0:
            c.text((px(yr), y - 0.5), str(yr), pos="center", size="footnotesize")
    for yr, lines, level, col in ABOVE:
        top = y + (0.95 if level == 1 else 2.25)
        c.segment((px(yr), y), (px(yr), top), color="muted", width=0.8)
        c.point((px(yr), y), color=col, r=3.6)
        words(c, px(yr), top + 0.32 + 0.23 * (len(lines)), [str(yr)] + lines, 0.46, color="ink")
    rect(c, px(1866), 1.62, px(1873), 1.9, fill="muted", width=0.7)
    words(c, (px(1866) + px(1873)) / 2, 1.2, ["letters to Nägeli"], color="ink")
    c.path([(px(1884), 1.5), (px(1884), 2.2)], color="ink", width=0.9)
    c.text((px(1884), 1.2), "\\strut 1884 Mendel dies", pos="center", size="footnotesize")
