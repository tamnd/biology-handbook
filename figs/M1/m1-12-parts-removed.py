"""M1, Chapter 12, fig:m1-12-parts-removed. How much faster than no enzyme subtilisin is with and without its triad, and
how much one changed side chain costs."""

from _m1_12 import ENZ, Graph, inch
from bhb.figlib import figure, tint


def bar(c, g, x, low, high, floor=1, half=0.3):
    """A bar from the floor to `low`, with a pale part up to `high`."""
    for y0, y1, f in ((low, high, 0.8), (floor, low, 0.35)):
        if y1 > y0:
            c.path([g(x - half, y0), g(x + half, y0), g(x + half, y1), g(x - half, y1)], closed=True, color=ENZ,
                   fill=tint(ENZ, f), width=0.8)


@figure("m1-12-parts-removed", size=(5.29, 2.75), panels=2,
        alt="Two graphs with bars on a scale on which each step is ten times more. Panel a, how many times faster"
            " than with no enzyme: normal subtilisin ten to the power 9 to 10, without the triad about five hundred"
            " to five thousand. Panel b, the loss from one change: asparagine 155 to leucine in subtilisin 200 to 300"
            " times, aspartate 102 to asparagine in trypsin about 10,000 times, aspartate 189 to serine in trypsin"
            " about 100,000 times.")
def draw(a, b):
    inch(a)
    g = Graph(a, 1.65, 1.5, (0.4, 2.6), (1, 1e10), xticks=[1, 2], yticks=[1, 1e2, 1e4, 1e6, 1e8, 1e10], log=True,
              names=["normal|enzyme", "without|the triad"], ylabel="times faster than no enzyme")
    bar(a, g, 1, 1e9, 1e10)
    bar(a, g, 2, 5e2, 5e3)
    a.caption = "subtilisin"

    inch(b)
    g = Graph(b, 2.10, 1.5, (0.4, 3.6), (1, 1e6), xticks=[1, 2, 3], yticks=[1, 1e1, 1e2, 1e3, 1e4, 1e5, 1e6], log=True,
              names=["Asn 155|to Leu", "Asp 102|to Asn", "Asp 189|to Ser"], ylabel="times slower than normal")
    bar(b, g, 1, 200, 300)
    bar(b, g, 2, 1e4, 1e4)
    bar(b, g, 3, 1e5, 1e5)
    b.caption = "one side chain changed"
