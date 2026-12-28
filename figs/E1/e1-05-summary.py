"""E1, Chapter 5, fig:e1-05-summary. The chapter in three pictures: the mean beak that goes both ways, the ratio that is
multiplied by w, and the shares of pale and dark moths gone (Cook et al. 2012, Table 2: 21.3 and 29.2 per cent)."""

from _e1_05 import CODE, slab, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("e1-05-summary", size=(w(1), 2.35), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, the finches: a zigzag line of the mean beak that goes up at the dry year of 1977 and"
            " down after the wet year of 1983, and ends about where it began. Panel b, fitness as a number: three dots"
            " of one colour and three of another become a larger group in which the first colour has gained, with the"
            " words ratio times w in each generation. Panel c, the moth: two bars of the share of moths gone in a"
            " morning, 21 percent for the pale form and 29 percent for the dark form.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(-0.2, 6.2, -1.0, 5.4)
    a.path([(0.3, 0), (0.3, 4.6)], color="ink", width=0.9, arrow="->")
    a.path([(0.3, 0), (6.1, 0)], color="ink", width=0.9, arrow="->")
    a.path([(0.4, 1.3), (1.6, 1.5), (2.2, 3.5), (3.9, 3.3), (4.7, 1.7), (5.8, 1.35)], color="accent", width=1.6)
    a.text((0.3, 4.6), "mean beak", pos="above right", gap=1, size="footnotesize")
    a.text((2.2, 3.55), "1977, dry", pos="above right", gap=1, size="footnotesize")
    a.text((3.9, 1.6), "1983, wet", pos="below", gap=6, size="footnotesize")
    a.text((3.2, 0), "time", pos="below", gap=3, size="footnotesize")
    a.caption = "the finches"
    for k in range(3):
        b.circle((0.55, 3.9 - 0.8 * k), 0.3, fill="accent", color="ink", width=0.6)
        b.circle((1.3, 3.9 - 0.8 * k), 0.3, fill="white", color="ink", width=0.6)
    b.arrow((1.9, 3.1), (2.8, 3.1), color="ink", width=1.1)
    for k in range(16):
        first = k % 4 < 3 or k // 4 == 3
        b.circle((3.4 + 0.78 * (k % 4), 4.3 - 0.8 * (k // 4)), 0.3, fill="accent" if first and k != 15 else "white",
                 color="ink", width=0.6)
    b.text((3.0, 0.75), r"ratio $\times\,w$", pos="center", size="footnotesize")
    b.text((3.0, 0.0), "in each generation", pos="center", size="footnotesize")
    b.caption = "a number"
    c.segment((0.6, 0), (5.6, 0), color="ink", width=0.9)
    for x, v, fill, name in ((1.9, 21, 0.88, "pale"), (4.3, 29, 0.25, "dark")):
        slab(c, x - 0.75, x + 0.75, 0, v * 0.135, tint("ink", fill))
        c.label((x, v * 0.135), rf"{v}\%", pos="above", gap=3)
        c.text((x, 0), "\\strut " + name, pos="below", gap=2, size="footnotesize")
    c.text((3.1, 4.75), "gone in a morning", pos="above", gap=1, size="footnotesize")
    c.caption = "the moth"
