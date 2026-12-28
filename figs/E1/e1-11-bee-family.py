"""E1, Chapter 11, fig:e1-11-bee-family (04-workers-and-queens.md). A family of bees with one bar for each set of
chromosomes. The two sisters got different copies from the queen at this gene."""

from _e1_11 import CODE, WARM, bee, box, hatch, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

DARK = tint("ink", 0.35)
B, H = 0.34, 1.05        # the width and the height of a bar


def bar(c, x, y, kind):
    if kind == "hatched":
        hatch(c, x - B / 2, y, x + B / 2, y + H)
    else:
        box(c, x - B / 2, y, x + B / 2, y + H, fill={"dark": DARK, "pale": WARM}[kind], width=0.9)


@figure("e1-11-bee-family", size=(w(0.95), 7.9 / 2.54), aspect="equal",
        alt="A family of bees drawn with bars for chromosome sets. Top row: a queen with two bars, one dark and one"
            " hatched, and a male with one pale bar. Lines lead to a row of three offspring. Two sisters each have two"
            " bars: both have the same pale bar from the father, and one has the dark and the other the hatched bar of"
            " the mother. A brother has one bar, from the mother only. Under the sisters stands: father's half, always"
            " the same; mother's half, the same half of the time.")
def bee_family(c):
    sheet(c, 12.75, 7.9)
    kw = dict(color="muted", width=1.0)
    queen, male, s1, s2, bro = 8.0, 2.9, 1.9, 5.3, 10.9
    top, low = 5.75, 2.15
    words(c, queen + 0.9, 7.2, "queen", pos="right")
    words(c, male - 0.9, 7.2, "male", pos="left")
    bee(c, queen - 0.1, 7.35, 0.72, fill="white", flip=-1)
    bee(c, male + 0.05, 7.3, 0.55, fill="white")
    bar(c, queen - 0.27, top, "dark")
    bar(c, queen + 0.27, top, "hatched")
    bar(c, male, top, "pale")
    # the father gives his one set to both daughters, the queen one of two to each of the three young
    for x in (s1, s2):
        c.path([(male, top - 0.08), (male, 4.95), (x - 0.27, 4.95), (x - 0.27, low + H + 0.08)], **kw)
        c.path([(queen, top - 0.08), (queen, 4.45), (x + 0.27, 4.45), (x + 0.27, low + H + 0.08)], dash="dashed", **kw)
    c.path([(queen, 4.45), (bro, 4.45), (bro, low + H + 0.08)], dash="dashed", **kw)
    for x, mine in ((s1, "dark"), (s2, "hatched")):
        bar(c, x - 0.27, low, "pale")
        bar(c, x + 0.27, low, mine)
    bar(c, bro, low, "dark")
    for x, name in ((s1, "sister"), (s2, "sister"), (bro, "brother")):
        words(c, x, low - 0.32, name)
    box(c, 0.1, 0.95, 0.4, 1.25, fill=WARM)
    words(c, 0.5, 1.1, "father's half, always the same", pos="right")
    box(c, 0.1, 0.25, 0.4, 0.55, fill=DARK)
    hatch(c, 0.5, 0.25, 0.8, 0.55, gap=0.13)
    words(c, 0.9, 0.4, "mother's half, the same half of the time", pos="right")
