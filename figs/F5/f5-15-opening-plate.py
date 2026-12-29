"""F5, Chapter 15, fig:f5-15-opening-plate (index.md). Four rods in a channel, and the length at birth and at division of
the first ten cells of one lineage. The rods are our own drawing; the lengths are the data set dividing-rods."""

from _f5_15 import CODE, axes, cells, channel, rod, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.0)


@figure("f5-15-opening-plate", size=SIZE,
        alt="A narrow channel, closed at the bottom, with four rods in one file, the lowest one dark. Beside it open"
            " dots between 1.5 and 2.6 and filled dots between 3.5 and 4.8 micrometres against time, 0 to 320 minutes.")
def plate(c):
    sheet(c, *SIZE)
    x, r, y0, top = 0.36, 0.13, 0.2, 2.72
    channel(c, x, y0, top, r + 0.015)
    y = y0 + 0.02
    for k, long in enumerate((0.72, 0.5, 0.56, 0.42)):
        rod(c, x, y, y + long, r, fill="muted" if k == 0 else None)
        y += long + 0.03
    words(c, x + 0.27, y0 + 0.1, "closed end", pos="right")
    words(c, x + 0.27, y0 + 0.44, "followed", pos="right")
    words(c, x + 0.27, top - 0.12, "open end", pos="right")
    f = axes(c, (0, 330), (0, 5), (1.95, 0.5, 5.0, 2.45), [(t, str(t)) for t in (0, 100, 200, 300)],
             [(q, str(q)) for q in range(6)], "minutes", "length of the cell (µm)")
    t = 0
    for q in [q for q in cells() if q["lineage"] == 1][:10]:
        end = t + q["minutes"] - 1
        c.point(f(t, q["birth"]), hollow=True, r=2.0)
        c.point(f(end, q["division"]), r=2.0)
        t += q["minutes"]
    words(c, *f(165, 3.05), "division (filled)", pos="center")
    words(c, *f(165, 1.05), "birth (open)", pos="center")
