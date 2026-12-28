"""E1, Chapter 10, fig:e1-10-cost-of-males (02-the-price-of-sons.md). The count of a clone beside a sexual line, for
two young for each mother. Our own drawing."""

from _e1_10 import CODE, female, male, num, sheet, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [3.7, 2.75, 1.8, 0.85]


def sides(p, count):
    """The number of the generation at the left of each row and the number of females at the right."""
    words(p, 0.05, 4.55, "generation", pos="right", color="mutedtext", gap=0)
    words(p, 6.05, 4.55, "females", pos="left", color="mutedtext", gap=0)
    for k, y in enumerate(ROWS):
        num(p, 0.45, y, k, color="mutedtext")
        num(p, 5.65, y, count[k])


@figure("e1-10-cost-of-males", size=(w(0.95), 2.3), panels=2, cols=2,
        alt="Two panels side by side, each with four rows for generations 0 to 3. Panel a, the clone: one filled "
            "dot, then two, then four, then eight, each dot joined by lines to two dots below it. Panel b, with "
            "sex: in each row one filled dot and one open square; the dot is joined by lines to the dot and the "
            "square below it, and a square has no lines to a row below. At the right of each row stands the "
            "number of females: 1, 2, 4, 8 in panel a, and 1, 1, 1, 1 in panel b.")
def cost_of_males(a, b):
    for p, cap, count in ((a, "the clone", (1, 2, 4, 8)), (b, "with sex", (1, 1, 1, 1))):
        sheet(p, 6.1, 4.9)
        sides(p, count)
        p.caption = cap
    place = {(k, i): 3.0 + 4.0 * ((i + 0.5) / 2 ** k - 0.5) for k in range(4) for i in range(2 ** k)}
    for (k, i), x in place.items():
        if k:
            a.segment((place[k - 1, i // 2], ROWS[k - 1]), (x, ROWS[k]), color="muted", width=0.9)
    for (k, _), x in place.items():
        female(a, x, ROWS[k], 0.14, "accent")
    x = 2.3
    for k, y in enumerate(ROWS):
        if k < 3:
            b.segment((x, y), (x, ROWS[k + 1]), color="muted", width=0.9)
            b.segment((x, y), (x + 1.4, ROWS[k + 1]), color="muted", width=0.9)
        female(b, x, y, 0.14, "accent")
        male(b, x + 1.4, y, 0.13)
