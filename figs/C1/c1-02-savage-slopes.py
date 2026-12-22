"""C1, Chapter 2, fig:savage-slopes. How cell size scales with body size across mammals (savage2007)."""

from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

from _c1_02 import CODE  # noqa: F401

# name, slope, the 95 percent interval (or None for a point with no interval)
ROWS = [
    ("red cells", 0.0, (-0.02, 0.03)),
    ("liver cells", -0.03, (-0.08, 0.02)),
    ("fibroblasts", 0.0, (-0.07, 0.06)),
    ("granule nerve cells", 0.14, (0.06, 0.22)),
    ("Purkinje cells", 0.18, (0.14, 0.23)),
    ("fat cells", 0.13, None),
    ("fat cells", 0.17, None),
]


@figure("c1-02-savage-slopes", size=(WIDE, 2.6), aspect="auto",
        alt="A chart of slopes with error bars. Red cells, liver cells and fibroblasts have points on the "
            "line at 0. Small nerve cells of the cerebellum stand at 0.14, Purkinje cells at 0.18, and two "
            "sets of fat cells at 0.13 and 0.17. A dashed line far to the right, at 1, is marked: the cell "
            "grows as the body.")
def savage_slopes(c):
    n = len(ROWS)
    f = ph.Frame(c, (-0.1, 1.05), (0.4, n + 0.9))
    f.axes(x=r"\mathrm{slope}", y="", xunit="", xticks=[0, 0.5, 1.0], yticks=(), over=(0.03, 0.4))
    for x, mark in ((0.0, "one size in all mammals"), (1.0, "the cell grows as the body")):
        colour = "accent" if x == 0.0 else "muted"
        c.path([f(x, 0.4), f(x, n + 0.6)], color=colour, width=0.6, dash="dashed")
        c.label(f(x, n + 0.6), mark, pos="above", color=colour, math=False, size="footnotesize")
    for i, (name, slope, span) in enumerate(ROWS):
        y = n - i
        xerr = None if span is None else (span[1] - span[0]) / 2
        if span is not None:
            assert abs((span[0] + span[1]) / 2 - slope) < 0.03
        f.errorbars([slope], [y], xerr=xerr)
        c.text(f(-0.1, y), name, pos="left")
