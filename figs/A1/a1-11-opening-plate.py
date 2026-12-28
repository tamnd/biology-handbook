"""A1, Chapter 11, fig:a1-11-opening-plate (index.md). Eggs, larva, pupa and two adults of the seven-spot ladybird on the plants of a meadow."""

import numpy as np

from _a1_11 import curve, egg_group, grub, ladybird_open, ladybird_side, lead, put, round_pupa, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.55
SKY = tint("muted", 0.95)
BLADE = tint("ink", 0.80)
LEAF = tint("ink", 0.66)


def leaf(c, line, wide):
    """A leaf along a curve from its stalk to its tip, with a middle vein."""
    p = curve(line, 60)
    t = np.linspace(0, 1, 60)
    c.polygon(sh.tube(p, 0.02 + wide * np.sin(np.pi * t**0.8) ** 0.8), fill=LEAF, color="ink", width=0.8)
    c.path(p[2:-3], color="ink", width=0.6)


@figure("a1-11-opening-plate", size=(W, H), aspect="equal",
        alt="A meadow in early summer. In the middle a tall grass stem bends to the right. At its tip a round beetle with a dark head opens its two spotted wing "
            "cases, and two clear wings stand out behind them. A second beetle climbs the stem below, with three spots on the side that you see. On a leaf at "
            "the left lie seven small upright eggs. On a lower leaf walks a long dark larva with six legs. On the stem of the leaf hangs a rounded pupa.")
def plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.02, 0.02), (W - 0.02, 0.02), (W - 0.02, H - 0.02), (0.02, H - 0.02)], fill=SKY, color=None)
    rs = sh.rng("a1-11", "meadow")
    t = np.linspace(0, 1, 12)
    for _ in range(46):
        x, tall, lean = rs.uniform(0.1, W - 0.1), rs.uniform(0.7, 2.0), rs.uniform(-0.35, 0.35)
        lean = float(np.clip(lean, 0.06 - x, W - 0.06 - x))
        c.polygon(sh.tube(np.stack([x + lean * t**2, 0.03 + tall * t], axis=1), 0.055 * (1.08 - t)), fill=BLADE, color=None)
    # the plant at the left with its leaves
    stalk = curve([(1.30, 0.03), (1.24, 0.80), (1.34, 1.60), (1.26, 2.50), (1.30, 3.10)], 80)
    c.polygon(sh.tube(stalk, np.linspace(0.085, 0.04, 80)), fill=LEAF, color="ink", width=0.8)
    leaf(c, [(1.27, 2.30), (0.95, 2.52), (0.55, 2.52), (0.14, 2.32)], 0.26)
    leaf(c, [(1.31, 1.26), (1.62, 1.44), (2.05, 1.38), (2.42, 1.10)], 0.28)
    leaf(c, [(1.29, 2.95), (1.42, 3.12), (1.60, 3.14), (1.80, 3.04)], 0.14)
    for i in range(7):      # one egg after the other along the upper edge of the leaf
        x = 0.36 + 0.098 * i
        egg_group(c, put(x, float(np.interp(x, [0.36, 0.55, 0.75, 0.95], [2.545, 2.615, 2.630, 2.605])), 0.66, 14 - 5 * i), 1)
    grub(c, put(1.93, 1.57, 0.76, -8), 0.9)
    round_pupa(c, put(1.175, 1.70, 0.40, 88, flip=True), 0.85)
    # the grass stem with the two adults
    p = curve([(3.02, 0.03), (3.02, 0.9), (3.12, 1.7), (3.34, 2.25), (3.62, 2.52)], 90)
    c.polygon(sh.tube(p, np.linspace(0.075, 0.035, 90)), fill=LEAF, color="ink", width=0.8)
    leaf(c, [(3.03, 0.70), (3.25, 1.10), (3.62, 1.30), (4.10, 1.18)], 0.10)
    ladybird_side(c, put(2.955, 1.22, 0.58, 88), 0.95)
    ladybird_open(c, put(3.80, 2.66, 0.74, -48), 0.95)
    say(c, 0.10, 3.12, "eggs", pos="right")
    lead(c, (0.36, 3.02), (0.50, 2.91))
    say(c, 0.14, 1.72, "pupa", pos="right")
    lead(c, (0.58, 1.70), (1.10, 1.70))
    say(c, 1.95, 2.05, "larva")
    lead(c, (1.95, 1.95), (1.95, 1.72))
    say(c, 4.15, 1.62, "adult, climbing")
    lead(c, (3.60, 1.60), (2.90, 1.32))
    say(c, 2.40, 3.12, "adult, starting")
    lead(c, (2.95, 3.08), (3.42, 2.96))
