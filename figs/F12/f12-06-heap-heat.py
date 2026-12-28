"""F12, Chapter 6, fig:f12-06-heap-heat (05-the-warm-heap.md). Temperature in the middle of two compost heaps of about 120 kg, Bernal Pena and co-workers 2026.

The dots are the values that the text of the paper gives. The lines between them are drawn by hand; the dashed part is known only to be above 40 degrees."""

from _f12_06 import BROWN, GREEN, SUN, curve, rect, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.35
X0, Y0, KX, KY = 0.62, 0.55, 4.45 / 80, 2.35 / 75
ROOT = [(0, 22), (7, 41), (10, 69.1), (13, 40), (19, 40), (22, 40), (43, 40), (80, 27.5)]
FRUIT = [(0, 22), (7, 41), (13, 40), (28, 58), (46, 54.5), (49, 40), (80, 27.5)]
C1, C2 = BROWN, tint(GREEN, 0.10)


def f(d, t):
    return X0 + KX * d, Y0 + KY * t


@figure("f12-06-heap-heat", size=(W, H), aspect="equal",
        alt="A graph of the temperature in the middle of two heaps over 80 days. Both start near 22 degrees and are at 41 after the first week. The heap with peel of roots climbs to 69 degrees on day 10, dips below 40 around day 16, is above 40 again from day 22 to 43, and cools to between 25 and 30. The heap with peel of fruit climbs more slowly to 58 degrees on day 28, stays above 40 until day 49, and cools too.")
def draw(c):
    c.view(0, W, 0, H)
    rect(c, *f(0, 40), *f(80, 75), tint(SUN, 0.80))
    for t in range(0, 80, 20):
        c.path([f(0, t), f(80, t)], color="light", width=0.6)
        say(c, X0 - 0.08, f(0, t)[1], str(t), pos="left", gap=0)
    for d in range(0, 81, 20):
        c.path([f(d, 0), (f(d, 0)[0], Y0 - 0.06)], color="ink", width=0.8)
        say(c, f(d, 0)[0], Y0 - 0.17, str(d))
    c.path([f(0, 75), f(0, 0), f(80, 0)], color="ink", width=1.0)
    say(c, f(40, 0)[0], 0.12, "days")
    say(c, 0.06, 3.14, "degrees Celsius", pos="right", gap=0)
    c.spline([f(*p) for p in ((0, 22), (3, 31), (7, 41), (10, 41.5), (13, 40.5), (18, 48), (23, 55), (28, 58), (36, 57), (42, 56), (46, 54.5), (49, 40), (56, 33), (66, 29), (80, 27.5))], color=C2, width=2.0)
    c.spline([f(*p) for p in ((0, 22), (3, 31), (7, 41), (8.4, 57), (10, 69.1), (11.4, 56), (13, 40), (16, 36), (19, 37), (22, 40))], color=C1, width=2.0)
    c.spline([f(*p) for p in ((22, 40), (27, 44), (34, 45.5), (39, 44), (43, 40))], color=C1, width=2.0, dash="dashed")
    c.spline([f(*p) for p in ((43, 40), (50, 33), (62, 28.5), (80, 26.5))], color=C1, width=2.0)
    for pts, col in ((((13, 40), (28, 58), (46, 54.5), (49, 40)), C2), (((0, 22), (7, 41), (10, 69.1), (13, 40), (22, 40), (43, 40)), C1)):
        for p in pts:
            c.circle(f(*p), 0.042, fill=col, color="white", width=0.7)
    say(c, *f(12.2, 70), "peel of roots: 69 on day 10", pos="right", gap=0)
    say(c, *f(30, 62.5), "peel of fruit: 58 on day 28", pos="right", gap=0)
    say(c, *f(79, 44), "above 40", pos="left", gap=0)
