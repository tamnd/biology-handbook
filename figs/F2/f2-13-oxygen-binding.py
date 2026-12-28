"""F2, Chapter 13, fig:oxygen-binding. A schematic S-shaped binding curve, with the muscle and lung bands marked."""

from _f2_13 import CODE, w
from bhb.figlib import figure, tint

WIDE, FULL, HALF = 3.55, 1.6, 1.35          # the axis, the height of "full", and the place of "half full", in inches


def held(x):
    """A schematic S-shaped curve from empty to full."""
    return FULL * x ** 3.2 / (HALF ** 3.2 + x ** 3.2)


@figure("f2-13-oxygen-binding", size=(w(0.85), 2.8),
        alt="A schematic S-shaped curve. The horizontal axis is the partial pressure of oxygen, low on the left and"
            " high on the right. The vertical axis is the fraction of haemoglobin carrying oxygen, from empty to"
            " full. The curve rises steeply in the middle and flattens near full on the right. A shaded band on the"
            " left, at low partial pressure, is marked hard-working muscle, where the curve is low and haemoglobin gives oxygen"
            " up. A shaded band on the right, at high partial pressure, is marked lungs, where the curve is high and"
            " haemoglobin fills. An arrow between the two bands marks the oxygen handed over on each trip.")
def oxygen_binding(c):
    for x, half, words, fill in ((0.75, 0.33, "hard-working muscle", tint("water", 0.75)), (3.0, 0.33, "lungs", tint("energy", 0.7))):
        c.polygon([(x - half, 0), (x + half, 0), (x + half, 1.75), (x - half, 1.75)], fill=fill, color=None)
        c.text((x, 1.77), words, pos="above")
    c.arrow((0, 0), (WIDE + 0.15, 0), width=0.9)
    c.arrow((0, 0), (0, 2.0), width=0.9)
    c.path([(WIDE * i / 100, held(WIDE * i / 100)) for i in range(101)], color="accent", width=1.7)
    for x in (0.75, 3.0):
        c.point((x, held(x)), color="ink", r=2.4)
    for y, words in ((0, "empty"), (FULL, "full")):
        c.tick((0, y), (1, 0))
        c.text((-0.05, y), words, pos="left")
    c.text((-0.42, 2.04), "haemoglobin that carries oxygen", pos="above right")
    c.text((WIDE / 2, -0.06), "partial pressure of oxygen", pos="below")
    c.arrow((2.64, 0.3), (1.12, 0.3), width=1.8)
    c.text((1.88, 0.34), "oxygen handed over", pos="above")
