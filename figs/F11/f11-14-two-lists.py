"""F11, Chapter 14, fig:two-lists. Authors by country of the institution, read from data/F11/two-author-lists."""

from _f11_14 import CODE, box, mid, rows, w  # noqa: F401
from bhb.figlib import figure, tint

LEFT, RIGHT = rows("countries.csv", "mirror_life_2024"), rows("countries.csv", "citizens_2020")
assert sum(n for _, n in LEFT) == 38 and len(LEFT) == 9 and LEFT[0] == ("United States", 25)
assert sum(n for _, n in RIGHT) == 25 and len(RIGHT) == 10 and RIGHT[0] == ("Australia", 10)
STEP, TOP, UNIT = 0.215, 2.42, 1.17 / 25


@figure("f11-14-two-lists", size=(w(1), 3.05), aspect="equal",
        alt="Two bar charts side by side with the number of authors by country of the institution, on the same scale. "
            "Left, the warning on mirror life, 2024, 38 authors: United States 25, United Kingdom 4, China 3, and one "
            "each in Brazil, France, Germany, India, Japan and Singapore. Right, the call for a panel of citizens, 2020, "
            "25 authors: Australia 10, France 3, United Kingdom 3, Brazil 2, United States 2, and one each in Belgium, "
            "Canada, Denmark, Germany and South Africa.")
def two_lists(c):
    for x, data, head in ((1.14, LEFT, ["Mirror life, 2024", "38 authors"]), (3.9, RIGHT, ["Panel of citizens, 2020", "25 authors"])):
        mid(c, x + 0.17, 2.84, head)
        c.segment((x, TOP + 0.12), (x, TOP - STEP * 9 - 0.12), color="ink", width=1.0)
        for k, (name, n) in enumerate(data):
            y = TOP - STEP * k
            box(c, x, y - 0.065, x + n * UNIT, y + 0.065, fill=tint("series1", 0.35), color="ink", width=0.6)
            c.text((x - 0.03, y), name, pos="left", size="footnotesize")
            c.text((x + n * UNIT + 0.01, y), str(n), pos="right", size="footnotesize", math=False)
    mid(c, w(1) / 2, 0.1, "number of authors, by the country where they work", color="mutedtext")
