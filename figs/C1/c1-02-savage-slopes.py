"""C1, Chapter 2, fig:savage-slopes. How cell size scales with body size across mammals (savage2007)."""

from _c1_kit import inches, lines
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


@figure("c1-02-savage-slopes", size=(4.25, 2.6), aspect="auto",
        alt="A chart of slopes with error bars. Red cells, liver cells and fibroblasts have points on the "
            "line at 0. Small nerve cells of the cerebellum stand at 0.14, Purkinje cells at 0.18, and two "
            "sets of fat cells at 0.13 and 0.17. A dashed line far to the right, at 1, is marked: the cell "
            "grows as the body.")
def savage_slopes(c):
    n = len(ROWS)
    inches(c, 4.25, 2.6)
    f = ph.Frame(c, (-0.12, 1.1), (0.4, n + 0.6), box=(1.45, 0.42, 3.85, 2.05))
    f.axes(x="", y="", xunit="", xticks=[0, 0.5, 1.0], yticks=(), over=(0.15, 0.0), grid=False)
    c.label((4.12, 0.0), r"\mathrm{slope}", pos="above left", gap=1)
    for x, mark, colour, at in ((0.0, "one size in\\\\all mammals", "accent", 0), (1.0, "the cell grows\\\\as the body", "ink", 0)):
        c.path([f(x, 0.4), f(x, n + 0.6)], color=colour, width=0.8, dash="dashed")
        lines(c, f(x, n + 0.6) + (at, 0.02), mark, pos="above", color=colour)
    for i, (name, slope, span) in enumerate(ROWS):
        y = n - i
        xerr = None if span is None else (span[1] - span[0]) / 2
        if span is not None:
            assert abs((span[0] + span[1]) / 2 - slope) < 0.03
        f.errorbars([slope], [y], xerr=xerr)
        c.text(f(-0.12, y), name, pos="left", gap=4)
