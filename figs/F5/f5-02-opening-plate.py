"""F5, Chapter 2, fig:f5-02-opening-plate (index.md). A whooping crane beside a scale of 1.5 metres, and one dot for
each winter count of its flock. The crane is our own drawing; the counts are the data set whooping-cranes."""

from _f5_02 import CODE, axes, crane, cranes, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.0)


@figure("f5-02-opening-plate", size=SIZE,
        alt="A white crane with a red crown and long black legs in shallow water beside a scale of 1.5 metres, and a"
            " graph with one dot for each winter from 1938 to 2003 that climbs from about 20 birds to 194.")
def plate(c):
    sheet(c, *SIZE)
    ground, high = 0.42, 2.2
    # the marsh: water, ripples and grass
    c.polygon([(0.08, 0.18), (2.0, 0.18), (2.0, 0.56), (0.08, 0.56)], fill=tint("ink", 0.92), color=None)
    c.segment((0.08, 0.56), (2.0, 0.56), color="muted", width=0.6)
    crane(c, 1.12, ground, high)
    for x0, x1, y in ((0.86, 1.02, 0.5), (1.24, 1.44, 0.5), (0.62, 0.84, 0.34), (1.4, 1.74, 0.32), (1.0, 1.2, 0.27)):
        c.segment((x0, y), (x1, y), color="muted", width=0.6)
    for x, lean, tall in ((1.78, 0.04, 0.5), (1.84, 0.1, 0.42), (1.73, -0.05, 0.38), (1.9, 0.05, 0.55)):
        c.path([(x, 0.5), (x + 0.3 * lean, 0.5 + 0.6 * tall), (x + lean, 0.5 + tall)], color="muted", width=0.9)
    # the scale
    c.segment((0.3, ground), (0.3, ground + high), color="ink", width=0.8)
    for k in range(4):
        y = ground + high * k / 3
        c.segment((0.3, y), (0.37, y), color="ink", width=0.8)
        c.text((0.27, y), ("0", "0.5", "1", "1.5 m")[k], pos="left" if k < 3 else "above", size="footnotesize", gap=2,
               tick=True)
    # the counts
    f = axes(c, (1936, 2006), (0, 200), (2.75, 0.5, 5.0, 2.4), [(t, str(t)) for t in (1940, 1960, 1980, 2000)],
             [(t, str(t)) for t in (0, 50, 100, 150, 200)], "winter", "birds in the flock")
    for t, n in zip(*cranes()):
        c.point(f(t, n), r=1.35)
    c.segment(f(1941, 21), f(1941, 60), color="muted", width=0.5)
    words(c, *f(1938, 69), "16 in 1941", pos="right")
    words(c, *f(2004.5, 212), "194 in 2003", pos="left")
