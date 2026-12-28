"""C1, Chapter 6, fig:what-crosses. What slips through the oil of the membrane on its own, and what does not. Small and uncharged crosses; large or charged is held back. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_06 import POTASSIUM, SODIUM, SOLUTE, WATER, ball, bilayer, crooked, ion, membrane, protein, sugar, water


CODE = "C1"


def small_molecule(c, p, sym, r=0.34):
    c.circle(p, r, fill=tint("light", 0.2), color="ink")
    c.label((p[0], p[1] + r + 0.1), sym, pos="above")


def bounce(c, x):
    """An accent arrow comes down to the oil and springs back: the particle is turned away."""
    c.arrow((x, 1.5), (x, 1.15), color="accent", width=1.3)
    c.arrow((x + 0.22, 1.15), (x + 0.5, 1.7), color="accent", width=1.3)


@figure("c1-06-what-crosses", size=(4.5, 2.75),
        alt="A horizontal lipid bilayer with an oily middle. On the left, oxygen and carbon dioxide cross straight down through the oil and water crosses by a thin dashed crooked arrow. On the right, a glucose ring and a sodium ion with a shell of water bounce back off the membrane, held out.")
def what_crosses(c):
    inches(c, 4.5, 2.75)
    y = 1.12
    membrane(c, [(0.62, 4.36)], y)
    c.text((0.0, y + 0.42), "outside", pos="right", gap=0, color="muted")
    c.text((0.0, y - 0.42), "inside", pos="right", gap=0, color="muted")
    top, high = y + 0.3, 1.98
    # Small and uncharged: straight through the oil. Water also crosses, but slowly: a thin crooked arrow.
    for x, name in ((0.86, r"\mathrm{O_2}"), (1.22, r"\mathrm{CO_2}")):
        c.circle((x, high), 0.075, fill=tint("light", 0.2), color="ink")
        c.label((x, high + 0.08), name, pos="above", gap=2)
        c.arrow((x, high - 0.11), (x, y - 0.45), color="ink", width=1.2)
    water(c, (1.65, high), r=0.07)
    c.text((1.65, high + 0.08), "water", pos="above", gap=2, color=WATER)
    crooked(c, (1.65, high - 0.1), (1.65, y - 0.45), color=WATER, amp=0.035, waves=4)
    lines(c, (1.22, 0.24), r"small and uncharged:\\through the oil")
    # Large or charged: turned back at the oil.
    sugar(c, (2.2, high), 0.09)
    c.text((2.2, high + 0.08), "glucose", pos="above", gap=2, color=SOLUTE)
    ions = ((2.72, r"\mathrm{K^+}", POTASSIUM), (3.05, r"\mathrm{Cl^-}", "protein"),
            (3.4, r"\mathrm{Ca^{2+}}", "energy"))
    for x, name, col in ions:
        ball(c, (x, high), col)
        c.label((x, high + 0.08), name, pos="above", gap=2, color=col)
    cx = 3.98
    c.circle((cx, high), 0.13, fill=tint(SODIUM, 0.45), color=SODIUM)
    c.label((cx, high), r"\mathrm{Na^+}", pos="center", color="ink", size="footnotesize")
    for a in range(0, 360, 45):
        water(c, (cx + 0.215 * np.cos(np.radians(a)), high + 0.215 * np.sin(np.radians(a))), r=0.05)
    c.text((cx + 0.4, high + 0.36), "shell of water", pos="above left", gap=0, color=WATER)
    for x in (2.2, 2.72, 3.05, 3.4, cx):
        c.path([(x - 0.07, high - 0.29), (x, top - 0.02), (x + 0.07, high - 0.29)], color="accent", width=1.2, arrow="->")
    lines(c, (3.2, 0.24), r"large or charged:\\held back", color="accent")
