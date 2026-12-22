"""C1, Chapter 6, fig:across-scales. One rule, water goes to the saltier side, at five very different sizes: a paramecium bailing out leaked water, a root hair drawing water from soil, a kidney tubule saving water, a mangrove pushing salt from its leaf, and a sea fish losing water to the sea. Osmosis is a crooked water arrow; a pump is a smooth arrow. No common scale: each stop names its own size. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_06 import SOLUTE, WATER, crooked

CODE = "C1"

PLANT = "plastid"      # the green of a plant cell, as plastids in Chapter 5


def oval(c, cx, cy, a, b, color, k=0.4):
    t = np.linspace(0, 2 * np.pi, 48)
    c.polygon(np.stack([cx + a * np.cos(t), cy + b * np.sin(t)], axis=1),
              fill=tint(color, k), color=color)


def star(c, p, r, color):
    t = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    rr = r * (1 + 0.6 * (np.arange(12) % 2))
    c.polygon(np.stack([p[0] + rr * np.cos(t), p[1] + rr * np.sin(t)], axis=1),
              fill=tint(color, 0.5), color=color)


@figure("c1-06-across-scales", size=(5.3, 2.4),
        alt="Five stops left to right, each with a crooked water arrow for osmosis. A paramecium with a star-shaped contractile vacuole bailing water out, marked fresh water leaks in. A plant root hair drawing water from soil. A kidney tubule with salt pumped out and water following, marked the body saves water. A mangrove leaf with a salt gland pushing out crystals, marked salt pumped out. A sea fish losing water to the salty sea. Each stop names its own size.")
def across_scales(c):
    # 1. Paramecium: fresh water leaks in, a contractile vacuole bails it out (a pump, smooth arrow).
    oval(c, -12, 0, 1.7, 1.0, WATER, k=0.75)
    star(c, (-12, 0), 0.4, WATER)
    crooked(c, (-14, 1.6), (-12.8, 0.7), color=WATER, amp=0.12, waves=2)
    c.arrow((-12, 0), (-10.6, 1.1), color="ink", width=1.2)
    c.text((-12, 2.7), "water leaks in", pos="center", size="footnotesize")
    c.text((-12, -2.2), "paramecium, 0.2 mm", pos="center", color="muted", size="footnotesize")

    # 2. Root hair: water crosses in from the soil by osmosis.
    c.polyline([(-7.2, -1.6), (-7.2, 1.6)], color=PLANT, width=2.0)
    c.polyline([(-6.0, -1.6), (-6.0, 1.6)], color=PLANT, width=2.0)
    c.polyline([(-6.0, 0.4), (-3.9, 0.9)], color=PLANT, width=1.6)
    crooked(c, (-3.4, 1.6), (-4.2, 1.0), color=WATER, amp=0.12, waves=2)
    c.text((-6, 2.7), "water from soil", pos="center", size="footnotesize")
    c.text((-6, -2.2), "root hair, 1 mm", pos="center", color="muted", size="footnotesize")

    # 3. Kidney tubule: salt pumped out (smooth), water follows by osmosis (crooked).
    t = np.linspace(-1.4, 1.4, 40)
    c.polyline(np.stack([0 + 0.9 * np.sin(2.0 * t), t], axis=1), color="ink", width=2.0)
    c.polyline(np.stack([1.4 + 0.9 * np.sin(2.0 * t), t], axis=1), color="ink", width=2.0)
    c.arrow((0.7, 0.6), (2.4, 0.6), color="ink", width=1.1)
    crooked(c, (0.7, -0.4), (2.4, -0.4), color=WATER, amp=0.12, waves=2)
    c.text((0.7, 2.7), "water saved", pos="center", size="footnotesize")
    c.text((0.7, -2.2), "tubule, 0.05 mm", pos="center", color="muted", size="footnotesize")

    # 4. Mangrove leaf: a salt gland pushes salt crystals out.
    oval(c, 6.3, 0.2, 1.7, 0.9, PLANT, k=0.5)
    for dx in (-0.4, 0.3, 0.9):
        c.circle((6.3 + dx, 1.3), 0.12, fill=tint(SOLUTE, 0.3), color=SOLUTE)
    c.arrow((6.3, 0.6), (6.3, 1.1), color="ink", width=1.1)
    c.text((6.3, 2.7), "salt pushed out", pos="center", size="footnotesize")
    c.text((6.3, -2.2), "leaf, a few cm", pos="center", color="muted", size="footnotesize")

    # 5. Sea fish: the salty sea pulls water out, so the fish must drink and pump salt back.
    oval(c, 12, 0, 1.7, 0.9, WATER, k=0.8)
    c.polygon([(13.6, 0), (14.6, 0.7), (14.6, -0.7)], fill=tint(WATER, 0.8), color=WATER)
    c.circle((11.0, 0.25), 0.12, fill="ink", color="ink")
    crooked(c, (12, -0.6), (12, -1.8), color=WATER, amp=0.12, waves=2)
    c.text((12, 2.7), "water pulled out", pos="center", size="footnotesize")
    c.text((12, -2.4), "sea fish, tens of cm", pos="center", color="muted", size="footnotesize")
