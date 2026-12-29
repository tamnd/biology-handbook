"""G2, Chapter 9, fig:g2-09-splice-strip. Intron 1 of the beta-globin gene: the normal join, and three ways to lose it."""

from _g2_09 import CODE, EXON, FIVE, RNA, THREE, bar, cross, exon, hop, inch, say, tint  # noqa: F401
from bhb.figlib import figure

PANELS = 4
X0, S = 0.3, 4.62 / 420


def place(p):
    return X0 + p * S


@figure(
    "g2-09-splice-strip",
    size=(5.29, 3.6),
    alt=(
        "Four panels, each with exon 1, intron 1 and the start of exon 2 to one scale. Panel a, normal: one arc joins the end of exon 1 to the start of exon 2. Panel b, "
        "the first base of the intron is changed: a cross on the site, and three dashed arcs start at hidden places, two in exon 1 and one in the intron. "
        "Panel c, a new end in the intron: a thick arc marked 90% lands at the new AG, 19 bases before the exon, and a thin arc marked 10% lands at the exon. "
        "Panel d, a hidden start in exon 1: one arc starts 16 bases before the end of exon 1, the other at the end."
    ))
def splice_strip(c):
    inch(c)
    rows = ("(a)~normal", "(b)~first base of the intron", "(c)~a new end in the intron", "(d)~a hidden start in exon 1")
    for k, words in enumerate(rows):
        y = 2.88 - 0.91 * k
        say(c, 0, y + 0.55, words, pos="right", gap=0)
        c.path([(place(142), y), (place(272), y)], color=RNA, width=1.6)
        exon(c, place, 1, 142, y)
        exon(c, place, 273, 420, y)
        c.text((place(0), y), FIVE, pos="left", gap=2.5)
        c.text((place(420), y), THREE, pos="right", gap=2.5)
        up = y + 0.12
        arc = lambda a, b, h, **kw: c.spline(hop((place(a), up), (place(b), up), h), color="ink", **kw)  # noqa: E731, B023
        if k == 0:
            arc(142, 272, 0.24, width=1.5)
            say(c, place(96), y, "exon 1")
            say(c, place(207), y - 0.11, "intron 1")
            say(c, place(346), y, "exon 2")
        if k == 1:
            for a, h in ((104, 0.34), (126, 0.25), (154, 0.15)):
                arc(a, 272, h, width=1.2, dash="dashed")
            cross(c, place(143), y, 0.055)
        if k == 2:
            arc(142, 253, 0.2, width=2.2)
            arc(142, 272, 0.36, width=0.9)
            bar(c, place(253), place(272), y, 0.1, fill="white")
            c.path([(place(252), y - 0.17), (place(252), y - 0.07)], width=1.6)
            c.text((place(195), up + 0.02), r"$90\%$", pos="center")
            c.text((place(262), up + 0.21), r"$10\%$", pos="right", gap=2)
        if k == 3:
            arc(126, 272, 0.34, width=1.5)
            arc(142, 272, 0.18, width=1.5)
            c.path([(place(126), y - 0.11), (place(126), y + 0.11)], width=1.2, dash="dashed")
