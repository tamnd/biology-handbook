"""C1, Chapter 6, fig:across-scales. One rule, water goes to the saltier side, at five very different sizes: a paramecium bailing out leaked water, a root hair drawing water from soil, a kidney tubule saving water, a mangrove pushing salt from its leaf, and a sea fish losing water to the sea. Osmosis is a crooked water arrow; a pump is a smooth arrow. No common scale: each stop names its own size. A drawing of our own, not to scale."""

import numpy as np

from _c1_kit import inches, lines, slipper
from bhb.figlib import figure, tint
from bhb.figlib.bio import fish
from _c1_06 import SOLUTE, WATER, crooked, membrane, soft, water


CODE = "C1"

PLANT = "plastid"      # the green of a plant cell, as plastids in Chapter 5


def star(c, p, r, color):
    t = np.linspace(0, 2 * np.pi, 12, endpoint=False)
    rr = r * (1 + 0.6 * (np.arange(12) % 2))
    c.polygon(np.stack([p[0] + rr * np.cos(t), p[1] + rr * np.sin(t)], axis=1), fill=tint(color, 0.5), color=color)


def leaf(c, x, y, a, b):
    """A pointed leaf that lies along x, with its midrib."""
    t = np.linspace(0, 1, 24)
    up = [(x - a + 2 * a * q, y + b * np.sin(np.pi * q) ** 0.8) for q in t]
    down = [(p, 2 * y - q) for p, q in up[::-1]]
    c.polygon(up + down[1:-1], fill=tint(PLANT, 0.5), color=PLANT)
    c.segment((x - a - 0.08, y), (x + 0.8 * a, y), color=PLANT, width=1.0)


@figure("c1-06-across-scales", size=(5.3, 2.5),
        alt="Five stops left to right. Thin crooked arrows stand for water that crosses by osmosis, smooth arrows"
            " for what is pumped. A single-celled paramecium in pond water with a star-shaped bladder emptying"
            " water out. A plant root hair drawing water from soil. A kidney tubule pumping salt out through its"
            " wall, with water following. A mangrove leaf pushing out salt that dries to crystals. A sea fish"
            " losing water to the sea. Each stop names what moves, and its own size.")
def across_scales(c):
    inches(c, 5.3, 2.5)
    xs = [0.5 + 1.045 * k for k in range(5)]
    y = 1.22
    heads = (r"water\\leaks in", r"water\\from soil", r"water\\saved", r"salt\\pushed out", r"water\\pulled out")
    feet = (r"paramecium,\\0.2 mm", r"root hair,\\1 mm", r"tubule,\\0.05 mm", r"leaf,\\a few cm", r"sea fish,\\tens of cm")
    for x, up, low in zip(xs, heads, feet):
        lines(c, (x, 2.18), up)
        lines(c, (x, 0.2), low, color="muted")
    # 1. Paramecium: fresh water leaks in, a contractile vacuole bails it out (a pump, smooth arrow).
    x = xs[0]
    slipper(c, x, y, 0.8, 0.4, angle=20, hair=0.05, fill=tint(WATER, 0.8))
    star(c, (x + 0.12, y + 0.03), 0.075, WATER)
    c.arrow((x + 0.17, y - 0.04), (x + 0.38, y - 0.36), color="ink", width=1.2)
    crooked(c, (x - 0.36, y + 0.5), (x - 0.12, y + 0.06), color=WATER, amp=0.03, waves=3)
    crooked(c, (x - 0.32, y - 0.52), (x - 0.12, y - 0.1), color=WATER, amp=0.03, waves=3)
    # 2. Root hair: one cell of the skin of a root grows out among the grains of soil.
    x = xs[1]
    for k in range(4):
        if k != 2:
            c.rounded_rect(x - 0.42, y - 0.52 + 0.26 * k, x - 0.22, y - 0.26 + 0.26 * k, 0.02, fill=tint(PLANT, 0.7), color=PLANT)
    c.polygon(soft([(x - 0.42, y), (x - 0.22, y), (x - 0.22, y + 0.06), (x + 0.42, y + 0.06), (x + 0.42, y + 0.18),
                    (x - 0.22, y + 0.18), (x - 0.22, y + 0.26), (x - 0.42, y + 0.26)], 0.05), fill=tint(PLANT, 0.7), color=PLANT)
    for dx, dy, r in ((0.02, -0.38, 0.1), (0.3, -0.46, 0.07), (-0.08, -0.12, 0.06), (0.36, -0.14, 0.09), (0.0, 0.42, 0.08),
                      (0.34, 0.4, 0.1)):
        c.circle((x + dx, y + dy), r, fill=tint("membrane", 0.6), color="membrane", width=0.7)
    crooked(c, (x + 0.16, y - 0.3), (x + 0.12, y + 0.1), color=WATER, amp=0.03, waves=3)
    crooked(c, (x + 0.16, y + 0.5), (x + 0.19, y + 0.15), color=WATER, amp=0.03, waves=3)
    # 3. Kidney tubule, cut along: salt is pumped out through its wall (smooth), water follows (crooked).
    x = xs[2]
    for s in (1, -1):
        for k in range(4):
            c.rounded_rect(x + s * 0.24 - 0.08, y - 0.52 + 0.26 * k, x + s * 0.24 + 0.08, y - 0.26 + 0.26 * k, 0.03,
                           fill=tint("membrane", 0.75), color="membrane")
            c.point((x + s * 0.24, y - 0.39 + 0.26 * k), color="membrane", r=1.6)
    for s in (1, -1):
        c.arrow((x + s * 0.06, y + 0.26), (x + s * 0.47, y + 0.26), color="ink", width=1.2)
        crooked(c, (x + s * 0.06, y - 0.26), (x + s * 0.47, y - 0.26), color=WATER, amp=0.03, waves=3)
    # 4. Mangrove leaf: salt glands push the salt out, and it dries to crystals.
    x = xs[3]
    leaf(c, x, y - 0.06, 0.44, 0.3)
    for dx, dy in ((-0.2, 0.05), (0.02, 0.09), (0.24, 0.04)):
        c.arrow((x + dx, y + dy), (x + dx, y + dy + 0.3), color="ink", width=1.1)
        for a, b in ((-0.05, 0.36), (0.05, 0.38)):
            c.polygon(soft([(x + dx + a + p, y + dy + b + q) for p, q in ((-0.03, -0.03), (0.03, -0.03), (0.03, 0.03), (-0.03, 0.03))],
                           0.005), fill=tint(SOLUTE, 0.4), color=SOLUTE, width=0.7)
    # 5. Sea fish: the salty sea pulls water out, so the fish must drink and pump the salt back.
    x = xs[4]
    fish(c, at=(x - 0.44, y), long=0.68, level=1)
    crooked(c, (x - 0.16, y + 0.02), (x - 0.16, y - 0.48), color=WATER, amp=0.03, waves=3)
    crooked(c, (x + 0.06, y + 0.02), (x + 0.06, y - 0.48), color=WATER, amp=0.03, waves=3)
