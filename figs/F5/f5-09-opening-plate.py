"""F5, Chapter 9, fig:f5-09-opening-plate (index.md). A Canada lynx after a snowshoe hare, and the pelts of both from
1845 to 1935. The animals are our own drawing; the numbers are the data set hare-lynx-furs."""

from _f5_09 import CODE, HUNTER, PREY, axes, furs, hare, lynx, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.55)


@figure("f5-09-opening-plate", size=SIZE,
        alt="A lynx runs over snow to the right after a white hare. Below, one dot for each year for hare pelts and one"
            " square for lynx pelts, 1845 to 1935; both rise and fall about every ten years.")
def plate(c):
    sheet(c, *SIZE)
    # the snow, with the tracks behind
    c.polygon([(0.05, 2.0), (5.1, 2.0), (5.1, 2.32), (3.4, 2.36), (1.6, 2.3), (0.05, 2.35)], fill=tint("ink", 0.94),
              color=None)
    c.path([(0.05, 2.35), (1.6, 2.3), (3.4, 2.36), (5.1, 2.32)], color="muted", width=0.6)
    for x in (0.2, 0.42, 0.64):
        c.circle((x, 2.2 + 0.04 * (x > 0.3) * (x < 0.5)), 0.028, fill="muted", color=None)
    lynx(c, 1.5, 2.17, 1.35)
    hare(c, 3.95, 2.17, 0.98)
    # the pelts
    f = axes(c, (1843, 1937), (0, 160), (0.55, 0.42, 5.0, 1.6), [(t, str(t)) for t in range(1850, 1936, 20)],
             [(t, str(t)) for t in (0, 50, 100, 150)], "year", "thousand pelts")
    years, hares, cats = furs()
    r = 0.022
    for t, h, k in zip(years, hares, cats):
        c.circle(f(t, h), r, fill=PREY, color=None)
        x, y = f(t, k)
        c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=HUNTER, width=0.7)
    words(c, *f(1913, 128), "hares", pos="right", color=PREY)
    words(c, *f(1913, 105), "lynx", pos="right", color=HUNTER)
    x, y = f(1911, 128)
    c.circle((x, y), r, fill=PREY, color=None)
    x, y = f(1911, 105)
    c.polygon([(x - r, y - r), (x + r, y - r), (x + r, y + r), (x - r, y + r)], fill="white", color=HUNTER, width=0.7)
