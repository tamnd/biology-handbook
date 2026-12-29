"""F11, Chapter 14, fig:promise-to-law. The checks on orders of DNA, from a promise of 2009 to a duty of 2026."""

from _f11_14 import CODE, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint

X0, X1, Y = 0.3, 5.1, 1.42


def at(year):
    return X0 + (year - 2008) / 20 * (X1 - X0)


@figure("f11-14-promise-to-law", size=(w(1), 2.75), aspect="equal",
        alt="A time line from 2008 to 2028. Three open circles stand on it: 2009, firms promise; October 2010, advice in "
            "the United States; October 2024, advice in the United Kingdom. A square with a dashed outline stands at "
            "December 2025: a proposal in the European Union. A full square stands at November 2026: a duty in the "
            "United States for those who take public money. A key below reads: open circle, free to follow; dashed "
            "square, a proposal; full square, a duty.")
def promise_to_law(c):
    law = tint("series5", 0.35)
    c.segment((X0 - 0.15, Y), (X1 + 0.12, Y), color="ink", width=1.0, arrow="->")
    for year in range(2008, 2028):
        c.segment((at(year), Y - 0.04), (at(year), Y + 0.04), color="muted", width=0.7)
        if year in (2010, 2015, 2020, 2025):
            c.text((at(year), Y - 0.16), str(year), pos="center", size="footnotesize", color="mutedtext", math=False)
    r = 0.075
    marks = [(2009, "o", 0.42, 2.12, ["2009", "a promise", "among firms"]),
             (2010.8, "o", 1.5, 2.12, ["October 2010", "advice in the", "United States"]),
             (2024.8, "o", 3.32, 2.12, ["October 2024", "advice in the", "United Kingdom"]),
             (2025.95, "d", 4.62, 2.12, ["December 2025", "a proposal in the", "European Union"]),
             (2026.85, "s", 4.2, 0.72, ["November 2026", "a duty in the United States,", "for those with public money"])]
    for year, kind, x, y, name in marks:
        px, up = at(year), y > Y
        edge = y - 0.27 if up else y + 0.27
        c.path([(px, Y), (px, Y + (0.22 if up else -0.3)), (x, edge)], color="muted", width=0.7)
        if kind == "o":
            c.circle((px, Y), r, color="ink", width=1.2, fill="white")
        else:
            box(c, px - r, Y - r, px + r, Y + r, fill=law if kind == "s" else "white", width=1.2,
                dash="solid" if kind == "s" else "dashed")
        mid(c, x, y, name)
    c.circle((0.25, 0.14), r, color="ink", width=1.2, fill="white")
    c.text((0.36, 0.14), "free to follow", pos="right", size="footnotesize")
    box(c, 1.6 - r, 0.14 - r, 1.6 + r, 0.14 + r, fill="white", width=1.2, dash="dashed")
    c.text((1.71, 0.14), "a proposal", pos="right", size="footnotesize")
    box(c, 2.75 - r, 0.14 - r, 2.75 + r, 0.14 + r, fill=law, width=1.2)
    c.text((2.86, 0.14), "a duty", pos="right", size="footnotesize")
