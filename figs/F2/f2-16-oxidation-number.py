"""F2, Chapter 16, fig:oxidation-number. The oxidation number of carbon climbs from methane to carbon dioxide; each
step up is an oxidation."""

import math

from _f2_16 import CODE, RED, w  # noqa: F401
from _f2_kit import lines
from bhb.figlib import figure

STEP = 0.35
# name, formula, oxidation number, the atoms round the carbon: kind, angle, a double bond or not, a hydrogen on it
RUNGS = [
    ("methane", r"\mathrm{CH_4}", -4, [("H", 45, 1, None), ("H", 135, 1, None), ("H", 225, 1, None), ("H", 315, 1, None)]),
    ("methanol", r"\mathrm{CH_3OH}", -2, [("H", 90, 1, None), ("H", 180, 1, None), ("H", 270, 1, None), ("O", 0, 1, 45)]),
    ("methanal", r"\mathrm{HCHO}", 0, [("H", 120, 1, None), ("H", 240, 1, None), ("O", 0, 2, None)]),
    ("methanoic acid", r"\mathrm{HCOOH}", 2, [("H", 180, 1, None), ("O", 45, 2, None), ("O", -45, 1, 0)]),
    ("carbon dioxide", r"\mathrm{CO_2}", 4, [("O", 0, 2, None), ("O", 180, 2, None)]),
]


def picture(c, x, y, atoms):
    """A carbon atom at (x, y) with its neighbours on sticks."""
    def out(p, a, far):
        return p[0] + far * math.cos(math.radians(a)), p[1] + far * math.sin(math.radians(a))

    for kind, a, bonds, more in atoms:
        q = out((x, y), a, 0.25 if kind == "O" else 0.21)
        for side in ((0,) if bonds == 1 else (-0.025, 0.025)):
            c.segment(out((x, y), a + 90, side), out(q, a + 90, side), width=1.1)
        if more is not None:
            c.segment(q, out(q, more, 0.17), width=1.1)
            c.circle(out(q, more, 0.17), 0.05, fill="white", width=0.8)
        c.circle(q, 0.08 if kind == "O" else 0.05, fill=RED if kind == "O" else "white", width=0.8)
    c.circle((x, y), 0.09, fill="#8c8c8c", width=0.8)


@figure("f2-16-oxidation-number", size=(w(0.85), 3.3),
        alt="A vertical scale of the oxidation number of carbon, marked from minus four at the bottom to plus four at"
            " the top. Five carbon compounds sit at their oxidation numbers, from the bottom up: methane at minus four,"
            " methanol at minus two, methanal at zero, methanoic acid at plus two and carbon dioxide at plus four. An"
            " arrow pointing up the scale is labelled oxidation, the number rises, electrons lost. An arrow pointing"
            " down is labelled reduction, the number falls, electrons gained.")
def oxidation_number(c):
    c.segment((0, -4 * STEP - 0.1), (0, 4 * STEP + 0.1), width=1.0)
    for n in range(-4, 5):
        c.tick((0, n * STEP), (1, 0))
        if n % 2 == 0:
            c.label((-0.05, n * STEP), f"{{+}}{n}" if n > 0 else f"{{-}}{-n}" if n else "0", pos="left")
    for name, formula, n, atoms in RUNGS:
        y = n * STEP
        c.rounded_rect(0.12, y - 0.28, 2.42, y + 0.28, 0.06, color="light", width=0.8, fill="white")
        picture(c, 0.55, y, atoms)
        c.text((1.05, y + 0.02), name, pos="above right", gap=0)
        c.label((1.05, y - 0.02), formula, pos="below right", gap=0)
    c.arrow((2.62, -4 * STEP - 0.2), (2.62, 4 * STEP + 0.2), color="accent", width=1.6)
    c.arrow((3.86, 4 * STEP + 0.2), (3.86, -4 * STEP - 0.2), color="water", width=1.6)
    lines(c, (2.68, 2.4 * STEP), r"oxidation:\\electrons lost", pos="right", align="left", color="accent")
    lines(c, (3.8, -2.4 * STEP), r"reduction:\\electrons\\gained", pos="left", align="right", color="water")
