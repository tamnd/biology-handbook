"""F2, Chapter 6, fig:summary. Four small panels, one for each property of water: it holds heat, it has a tight
surface, its ice floats, and it wraps an ion in a shell. A strap reads "one net of hydrogen bonds, four surprises"."""

import math

from _f2_06 import CODE, WATER, flame, ion_ball, shell, strider, w
from _f2_kit import panels
from bhb.figlib import figure, tint


def heat(c):
    c.polygon([(-0.38, 0.12), (0.12, 0.12), (0.12, -0.12), (-0.38, -0.12)], color=None, fill=tint(WATER, 0.6))
    c.polyline([(-0.38, 0.25), (-0.38, -0.12), (0.12, -0.12), (0.12, 0.25)], width=1.1)
    for x in (-0.28, -0.13, 0.02):
        flame(c, (x, -0.36), 1.0)
    c.rounded_rect(0.3, -0.15, 0.37, 0.32, 0.03, width=0.8, fill="white")
    c.circle((0.335, -0.18), 0.06, width=0.8, fill="accent")
    c.segment((0.335, -0.15), (0.335, 0.0), color="accent", width=1.6)


def surface(c):
    strider(c, (0, -0.08), s=0.42, bed=0.45)


def ice(c):
    c.polygon([(-0.5, 0.1), (0.5, 0.1), (0.5, -0.36), (-0.5, -0.36)], color=None, fill=tint(WATER, 0.6))
    c.segment((-0.5, 0.1), (0.5, 0.1), color=WATER, width=1.1)
    c.rounded_rect(-0.32, -0.28, 0.32, 0.16, 0.03, color=WATER, width=1.0, fill="white")
    for x, y in ((-0.13, -0.06), (0.13, -0.06)):
        c.path([(x + 0.15 * math.cos(math.radians(60 * k + 30)), y + 0.15 * math.sin(math.radians(60 * k + 30)))
                for k in range(6)], closed=True, color="muted", width=0.9)


def ion(c):
    ion_ball(c, (0, 0), 0.1, "+")
    shell(c, (0, 0), "+", n=6, far=0.27, r=0.06)


PANELS = [
    (r"holds\\heat", heat, r"about\\4.2 kJ/(kg K)"),
    (r"a tight\\surface", surface, r"about\\0.072 N/m"),
    (r"ice that\\floats", ice, r"about 1/10\\roomier"),
    (r"the shell\\around an ion", ion, r"water wraps\\each charge"),
]


@figure("f2-06-summary", size=(w(0.95), 2.6),
        alt="Four panels in a row, each a property of water with its cause. Holds heat, a flame under water with a"
            " small thermometer rise, marked specific heat about 4.2 kilojoules per kilogram per kelvin. A tight"
            " surface, an insect on water, marked surface tension about 0.072 newtons per metre. Ice that floats, a"
            " block of ice bobbing with an open six-sided lattice drawn inside it. The shell around an ion, a central"
            " ion ringed by water molecules. Below all four, a line reads: one net of hydrogen bonds, four surprises.")
def summary(c):
    panels(c, PANELS, "one net of hydrogen bonds, four surprises")
