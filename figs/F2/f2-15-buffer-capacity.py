"""F2, Chapter 15, fig:buffer-capacity. A buffer is strongest at its pKa and useful within one step of it."""

from _f2_15 import CODE, w
from _f2_kit import lines
from bhb.figlib import figure, tint

STEP, HIGH = 0.6, 1.6          # inches for one unit of pH and for the peak


def capacity(d):
    """The capacity of one pair at d units of pH from its pKa, as a share of the peak."""
    r = 10 ** d
    return 4 * r / (1 + r) ** 2


@figure("f2-15-buffer-capacity", size=(w(0.85), 2.7),
        alt="A graph with pH along the bottom and buffer capacity up the side. A single hump rises to a peak and"
            " falls away on both sides. The peak sits above the point marked pKa on the horizontal axis. A shaded"
            " band one pH step wide on each side of the peak, from pKa minus one to pKa plus one, is marked the useful"
            " range. Outside the band the curve is low, marked one partner too scarce. The curve is schematic.")
def buffer_capacity(c):
    c.polygon([(-STEP, 0), (STEP, 0), (STEP, 1.75), (-STEP, 1.75)], fill=tint("plastid", 0.75), color=None)
    c.arrow((-3 * STEP, 0), (3.2 * STEP, 0), width=0.9)
    c.arrow((-3 * STEP, 0), (-3 * STEP, 1.85), width=0.9)
    c.text((-3 * STEP - 0.1, 1.9), "buffer capacity", pos="above right")
    c.label((3.2 * STEP, 0), r"\mathrm{pH}", pos="right")
    for d, name in ((-1, r"\mathrm{p}K_\mathrm{a}-1"), (0, r"\mathrm{p}K_\mathrm{a}"), (1, r"\mathrm{p}K_\mathrm{a}+1")):
        c.tick((d * STEP, 0), (0, 1))
        c.label((d * STEP, -0.04), name, pos="below")
    c.path([(0, 0), (0, HIGH)], color="muted", width=0.9, dash="dashed")
    c.path([(STEP * d / 20, HIGH * capacity(d / 20)) for d in range(-59, 60)], color="accent", width=1.7)
    c.text((0, 1.77), "the useful range", pos="above")
    for k in (-1, 1):
        lines(c, (1.95 * STEP * k, 0.62), r"one partner\\too scarce")
