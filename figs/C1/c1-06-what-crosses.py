"""C1, Chapter 6, fig:what-crosses. What slips through the oil of the membrane on its own, and what does not. Small and uncharged crosses; large or charged is held back. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import SODIUM, SOLUTE, WATER, bilayer, crooked, water

CODE = "C1"


def small_molecule(c, p, sym, r=0.34):
    c.circle(p, r, fill=tint("light", 0.2), color="ink")
    c.label((p[0], p[1] + r + 0.1), sym, pos="above")


def bounce(c, x):
    """An accent arrow comes down to the oil and springs back: the particle is turned away."""
    c.arrow((x, 1.5), (x, 1.15), color="accent", width=1.3)
    c.arrow((x + 0.22, 1.15), (x + 0.5, 1.7), color="accent", width=1.3)


@figure("c1-06-what-crosses", size=(4.5, 2.9),
        alt="A horizontal lipid bilayer with an oily middle. On the left, oxygen and carbon dioxide cross straight down through the oil and water crosses by a thin dashed crooked arrow. On the right, a glucose ring and a sodium ion with a shell of water bounce back off the membrane, held out.")
def what_crosses(c):
    bilayer(c, -8.8, 8.8, 0, h=2.0)
    c.text((-9.0, 1.4), "outside", pos="left", color="muted")
    c.text((-9.0, -1.4), "inside", pos="left", color="muted")
    # Small and uncharged: straight through the oil.
    small_molecule(c, (-7.2, 2.7), r"\mathrm{O_2}")
    c.arrow((-7.2, 2.2), (-7.2, -2.2), color="ink", width=1.2)
    small_molecule(c, (-5.2, 2.7), r"\mathrm{CO_2}")
    c.arrow((-5.2, 2.2), (-5.2, -2.2), color="ink", width=1.2)
    # Water: through the oil, but slowly, so a thin dashed crooked arrow.
    water(c, (-3.0, 2.7))
    c.label((-3.0, 3.05), r"\text{water}", pos="above", color=WATER, math=False)
    crooked(c, (-3.0, 2.2), (-3.0, -2.2), color=WATER, amp=0.18, waves=4)
    c.text((0.0, -2.7), "small and uncharged: through the oil", pos="center")
    # Glucose: large and water-loving, held back.
    t = np.linspace(0, 2 * np.pi, 6, endpoint=False) + np.pi / 6
    c.polygon(np.stack([1.0 + 0.55 * np.cos(t), 2.7 + 0.55 * np.sin(t)], axis=1),
              fill=tint(SOLUTE, 0.4), color=SOLUTE)
    c.label((1.0, 3.35), r"\text{glucose}", pos="above", color=SOLUTE, math=False)
    bounce(c, 1.0)
    # A sodium ion keeps a shell of water, so it is too wide and too charged to enter.
    cx = 5.2
    c.circle((cx, 2.7), 0.5, fill=tint(SODIUM, 0.45), color=SODIUM)
    c.label((cx, 2.7), r"\mathrm{Na^+}", pos="center", color=SODIUM)
    for a in range(0, 360, 60):
        water(c, (cx + 1.05 * np.cos(np.radians(a)), 2.7 + 1.05 * np.sin(np.radians(a))), r=0.24)
    c.label((cx + 1.5, 2.1), r"\text{shell of water}", pos="right", color=WATER, math=False)
    bounce(c, cx)
    c.text((0.0, -3.4), "large or charged: held back", pos="center", color="accent")
