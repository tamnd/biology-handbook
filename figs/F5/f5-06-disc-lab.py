"""F5, Chapter 6, fig:f5-06-disc-lab. The disc with yeast as a clock, and what the times say about the curve. The dots
are the simulated times of the table in the lab."""

from _f5_06 import CODE, Plot, disc, glass, w  # noqa: F401
from bhb.figlib import figure

ALT = ("a: a glass at three moments, with a paper disc at the bottom, half way up with bubbles, and at the surface. "
       "b: one divided by time against strength, 0 to 3 percent, with five dots, a curve that bends and a dashed "
       "straight line. c: strength times time against strength, with five dots near a line that starts at 6.5.")
DATA = [(3, 7.0), (2, 8.0), (1, 10.9), (0.5, 18.0), (0.25, 31.8)]


def line():
    """The least-squares line of strength times time against strength: the foot and the slope."""
    n = len(DATA)
    xs, ys = [s for s, _ in DATA], [s * t for s, t in DATA]
    mx, my = sum(xs) / n, sum(ys) / n
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sum((x - mx) ** 2 for x in xs)
    return my - b * mx, b


@figure("f5-06-disc-lab", size=(w(1), 2.5), panels=3, ratios=(0.95, 1.15, 1.1), alt=ALT)
def lab(a, b, c):
    foot, slope = line()
    assert abs(foot - 6.5) < 0.06 and abs(slope - 4.8) < 0.06
    a.view(0, 1.52, 0, 2.18)
    for x, up, bubbles, name in ((0.27, 0.04, 0, "sinks"), (0.77, 0.5, 5, "fizzes"), (1.27, 0.98, 5, "floats")):
        top = glass(a, x, 0.5, 0.44, 1.35, 0.8)
        disc(a, x, 0.5 + up + (0 if up < 0.9 else top - 0.5 - 0.98), 0.12, bubbles)
        if up > 0.2:
            for k, (u, v) in enumerate(((-0.05, 0.36), (0.07, 0.27), (0.0, 0.17))):
                a.circle((x + u, 0.5 + up - v), 0.013 + 0.004 * (k % 2), width=0.5, fill="white")
        a.text((x, 0.28), "\\strut " + name)
    a.caption = "the clock"

    b.view(0, 1.84, 0, 2.18)
    p = Plot(b, (0.38, 1.68, 0.47, 1.78), (0, 3.1), (0, 0.17))
    p.frame((0, 1, 2, 3), (0, 0.05, 0.1, 0.15), "percent", "1 / time (1/s)")
    first = 1 / 31.8 / 0.25
    p.draw(lambda s: first * s, 0, 0.17 / first, width=0.9, dash="dashed")
    p.draw(lambda s: s / (foot + slope * s), 0, 3.1, color="accent", width=1.4)
    c.view(0, 1.78, 0, 2.18)
    q = Plot(c, (0.36, 1.62, 0.47, 1.78), (0, 3.1), (0, 24))
    q.frame((0, 1, 2, 3), (0, 10, 20), "percent", "strength $\\times$ time")
    q.draw(lambda s: foot + slope * s, 0, 3.1, color="accent", width=1.4)
    for s, t in DATA:
        b.point(p.at(s, 1 / t), r=2.1)
        c.point(q.at(s, s * t), r=2.1)
    b.caption = "a curve that bends"
    c.caption = "the same as a line"
