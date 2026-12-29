"""F9, Chapter 9: what a simple rule of one factor expects for the brothers and sisters of ill people, and what the
unpublished study of Rudin found [@kosters2015].
"""

from _f9_09 import CODE, w, words  # noqa: F401
from bhb.figlib import figure

GROUPS = [(("both parents", "healthy"), 25.0, 7.43, "25", "7.4"), (("one parent", "ill"), 50.0, 23.82, "50", "23.8")]


@figure("f9-09-rudin-counts", size=(w(0.95), 3.2), aspect="equal",
        alt="Two pairs of bars with a scale from 0 to 50 in 100. Both parents healthy: one recessive factor expects 25 "
            "in 100, the study found 7.4. One parent ill: one dominant factor expects 50 in 100, the study found "
            "23.8. The found bar is less than half of the expected bar in both pairs.")
def counts(c):
    unit = 4.4 / 50
    c.segment((0, 0), (0, 4.7), color="ink", width=0.9)
    c.segment((0, 0), (8.0, 0), color="ink", width=0.9)
    for v in (0, 10, 20, 30, 40, 50):
        c.segment((-0.08, v * unit), (0, v * unit), color="ink", width=0.9)
        c.text((-0.15, v * unit), "\\strut " + str(v), pos="left", size="footnotesize", math=False)
    c.text((-0.6, 5.1), "\\strut ill brothers and sisters in 100", pos="right", size="footnotesize", math=False)
    for i, (name, exp, found, te, tf) in enumerate(GROUPS):
        x = 1.0 + 4.0 * i
        for dx, v, t, color in ((0, exp, te, "white"), (1.15, found, tf, "accent")):
            c.polygon([(x + dx, 0), (x + dx + 0.95, 0), (x + dx + 0.95, v * unit), (x + dx, v * unit)], color="ink",
                      width=0.9, fill=color)
            c.text((x + dx + 0.48, v * unit + 0.24), "\\strut " + t, pos="center", size="footnotesize", math=False)
        words(c, x + 1.05, -0.6, name)
    for y, color, lines in ((3.6, "white", ("expected from", "one factor")), (2.4, "accent", ("found in", "the study"))):
        c.polygon([(8.4, y - 0.15), (8.7, y - 0.15), (8.7, y + 0.15), (8.4, y + 0.15)], color="ink", width=0.9, fill=color)
        words(c, 8.85, y, lines, pos="right")
