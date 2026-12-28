"""E1, Chapter 16, fig:e1-16-common-garden (06-seeds-between-the-paving-stones.md). The idea of a common garden, and the
share of heavy seeds in populations of Crepis sancta, read by eye from a graph of Cheptou and others 2008, ref
cheptou2008."""

from _e1_16 import CODE, EARTH, hawksbeard, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

PANELS = 2
W, H = 2.6, 2.75
FIELDS = [8.7, 10.0, 11.7, 12.1]
STREET = [10.0, 13.9, 14.3, 14.3, 14.4, 14.7, 14.9]


@figure("e1-16-common-garden", size=(w(1), 3.15), panels=PANELS, cols=2,
        alt="Left, seeds of a plant in a street patch and of plants in a field go to one greenhouse, where two pots stand"
            " side by side. Right, a dot plot of the share of heavy seeds in the greenhouse. Four fields: 8.7, 10.0, 11.7"
            " and 12.1 percent. Seven street patches: 10.0, 13.9, 14.3, 14.3, 14.4, 14.7 and 14.9 percent.")
def common_garden(a, b):
    a.view(0, W, 0, H)
    for x0, x1 in ((0.08, 0.5), (0.74, 1.14)):
        a.polygon([(x0, 1.7), (x1, 1.7), (x1, 1.8), (x0, 1.8)], fill=tint("ink", 0.72), color="ink", width=0.7)
    a.polygon([(0.5, 1.7), (0.74, 1.7), (0.74, 1.76), (0.5, 1.76)], fill=tint(EARTH, 0.3), color="ink", width=0.6)
    hawksbeard(a, 0.62, 1.76, 0.58, heads=3)
    a.polygon([(1.44, 1.7), (2.52, 1.7), (2.52, 1.8), (1.44, 1.8)], fill=tint(EARTH, 0.5), color="ink", width=0.7)
    for x in (1.66, 1.98, 2.3):
        hawksbeard(a, x, 1.8, 0.5, heads=1)
    a.text((0.62, 2.58), "\\strut street")
    a.text((1.98, 2.58), "\\strut field")
    a.path([(0.72, 1.6), (0.95, 1.33)], color="ink", width=1.0, arrow="->")
    a.path([(1.88, 1.6), (1.65, 1.33)], color="ink", width=1.0, arrow="->")
    a.text((1.3, 1.52), "\\strut seeds")
    a.polygon([(0.55, 0.3), (2.05, 0.3), (2.05, 0.98), (1.3, 1.3), (0.55, 0.98)], fill="white", color="ink", width=1.0)
    for x in (1.3,):
        a.segment((x, 1.3), (x, 0.3), color="light", width=0.6)
    for x in (0.95, 1.65):
        a.polygon([(x - 0.13, 0.5), (x + 0.13, 0.5), (x + 0.09, 0.32), (x - 0.09, 0.32)], fill=tint(EARTH, 0.35), color="ink", width=0.7)
        hawksbeard(a, x, 0.5, 0.46)
    a.text((1.3, 0.12), "\\strut one greenhouse")
    a.caption = "the test"
    b.view(0, W, 0, H)
    f = ph.Frame(b, (8, 16), (0, 1), box=(0.15, 0.6, 2.45, 2.4))
    b.segment(f(8, 0), f(16, 0), width=0.7)
    for t in range(8, 17, 2):
        b.tick(f(t, 0), (0, 1))
        b.label(f(t, 0), str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    for y, vals, full, name in ((0.72, FIELDS, False, "from fields"), (0.22, STREET, True, "from the street")):
        b.segment(f(8, y), f(16, y), color="light", width=0.6)
        last, up = None, 0
        for v in vals:
            up = up + 1 if last is not None and v - last < 0.35 else 0
            last = v
            x, y0 = f(v, y)
            b.circle((x, y0 + 0.13 * up), 0.055, fill="accent" if full else "white", color="accent" if full else "ink", width=0.9)
        b.text((f(8, y)[0], f(8, y)[1] + 0.33), "\\strut " + name, pos="right")
    b.text((1.3, 0.16), "\\strut heavy seeds (percent)")
    b.caption = "in the greenhouse"
