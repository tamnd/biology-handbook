"""F5, Chapter 15, fig:f5-15-summary (summary.md). The chapter in four pictures: a pattern in the misses, data that the fit
has not seen, a number on which the result leans, and a place where a rival says something else."""

from _f5_15 import CODE, half, w, words  # noqa: F401
from bhb.figlib import figure, tint

HIGH = 1.95


@figure("f5-15-summary", size=(w(1), HIGH), panels=4, cols=4,
        alt="Four panels: dots that fall across a zero line; a line through dots on the left of an upright line and new"
            " dots on the right that leave it; two bars pushed by one percent, one of which grows a lot; two curves that"
            " part on the right, with a dot where they are far apart.")
def summary(cs):
    for c, name in zip(cs, ("pattern", "unseen", "leaning", "rival")):
        half(c, HIGH, cols=4)
        c.caption = name
    a, b, d, e = cs
    for c in (a, b, e):
        c.segment((0.06, 0.12), (0.06, 1.42), width=0.6, arrow="->")
    a.segment((0.06, 0.75), (1.12, 0.75), color="accent", width=1.0)
    for x, y in ((0.16, 1.24), (0.25, 1.05), (0.35, 1.1), (0.44, 0.88), (0.53, 0.9), (0.62, 0.72), (0.71, 0.7),
                 (0.8, 0.48), (0.9, 0.52), (1.0, 0.27)):
        a.point((x, y), r=1.6)
    for c in (b, e):
        c.segment((0.06, 0.12), (1.12, 0.12), width=0.6, arrow="->")
    b.segment((0.1, 0.27), (1.08, 1.32), color="accent", width=1.2)
    b.segment((0.66, 0.12), (0.66, 1.4), color="muted", width=0.8, dash="dashed")
    for x, y in ((0.16, 0.39), (0.26, 0.4), (0.35, 0.58), (0.45, 0.6), (0.55, 0.78)):
        b.point((x, y), r=1.6)
    for x, y in ((0.76, 0.8), (0.86, 0.79), (0.96, 0.7), (1.05, 0.62)):
        b.point((x, y), hollow=True, r=1.8)
    # two results before (grey) and after (outline) one percent more of a number
    for x, old, new in ((0.2, 0.5, 1.16), (0.78, 0.5, 0.56)):
        d.polygon([(x, 0.12), (x + 0.26, 0.12), (x + 0.26, 0.12 + old), (x, 0.12 + old)], fill=tint("ink", 0.7),
                  color="ink", width=0.8)
        d.path([(x, 0.12 + old), (x, 0.12 + new), (x + 0.26, 0.12 + new), (x + 0.26, 0.12 + old)], color="accent",
               width=1.2)
    d.segment((0.05, 0.12), (1.15, 0.12), width=0.6)
    words(d, 0.91, 0.86, "$+1$ \\%", color="accent")
    d.segment((0.33, 0.68), (0.33, 1.18), color="accent", width=1.0, arrow="->")
    xs = [0.1 + 0.95 * k / 40 for k in range(41)]
    e.path([(x, 0.25 + 0.75 * x - 0.02) for x in xs], color="accent", width=1.2)
    e.path([(x, 0.25 + 0.75 * x - 0.02 - 0.95 * max(0, x - 0.35) ** 1.7) for x in xs], color="ink", width=1.2,
           dash="dashed")
    e.point((1.0, 0.9), r=2.3)
