"""A1, Chapter 4, fig:a1-04-black-sea (04-a-comb-jelly-in-the-black-sea.md). The catch of anchovy of two countries (ref
kideys1994) and the mass of Mnemiopsis in the bay of Sevastopol before and after Beroe came (ref finenko2001)."""

from _a1_04 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

YEARS = (1988, 1989, 1990, 1991)
TURKEY = (295, 97, 66, 79)
SOVIET = (237, 65, 29, 6)
BAY = ((1995, 230), (2000, 50))
H, Y0 = 2.45, 0.32
WA, WB = 3.3, 1.8


def bar(c, x, wide, v, k, fill):
    c.polygon([(x, Y0), (x + wide, Y0), (x + wide, Y0 + k * v), (x, Y0 + k * v)], fill=fill, color="ink", width=0.8)
    c.text((x + wide / 2, Y0 + k * v), str(v), pos="above", gap=1)


@figure("a1-04-black-sea", size=(w(1), 2.85), panels=2, ratios=(WA, WB),
        alt="Panel a: catch of anchovy in thousand tonnes from 1988 to 1991. Turkey 295, 97, 66, 79; Soviet Union 237, 65, 29, 6."
            " Panel b: Mnemiopsis in the bay of Sevastopol, 230 grams under a square metre in 1995 and 50 grams in 2000.")
def black_sea(a, b):
    a.view(0, WA, 0, H)
    k, wide = 1.7 / 300, 0.34
    for i, y in enumerate(YEARS):
        x = 0.08 + 0.8 * i
        bar(a, x, wide, TURKEY[i], k, tint("accent", 0.15))
        bar(a, x + wide, wide, SOVIET[i], k, "white")
        a.text((x + wide, 0.13), str(y), size="footnotesize", tick=True)
    a.segment((0, Y0), (WA, Y0), color="ink", width=0.8)
    for j, (words, fill) in enumerate((("Turkey", tint("accent", 0.15)), ("Soviet Union", "white"))):
        y = 1.82 - 0.24 * j
        a.polygon([(1.6, y - 0.07), (1.78, y - 0.07), (1.78, y + 0.07), (1.6, y + 0.07)], fill=fill, color="ink", width=0.8)
        a.text((1.82, y), "\\strut " + words, pos="right")
    a.text((0.0, H - 0.08), "\\strut thousand tonnes of anchovy", pos="right", gap=0)
    a.caption = "two catches"
    b.view(0, WB, 0, H)
    k = 1.45 / 230
    for i, (y, v) in enumerate(BAY):
        x = 0.28 + 0.72 * i
        bar(b, x, 0.5, v, k, tint("muted", 0.55))
        b.text((x + 0.25, 0.13), str(y), size="footnotesize", tick=True)
    b.segment((0.08, Y0), (WB - 0.1, Y0), color="ink", width=0.8)
    lines(b, 0.0, H - 0.08, ["grams of \\textit{Mnemiopsis}", "under a square metre"], pos="right", gap=0)
    b.caption = "one bay"
