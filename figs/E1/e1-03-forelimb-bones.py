"""E1, Chapter 3, fig:e1-03-forelimb-bones. The bones of the front limb of a human, a bat, a pilot whale and a mole,
each from the shoulder down, the thumb side on the left. The same bone has the same colour in the four limbs.

Numbers of finger bones: human and mole 2-3-3-3-3. Bat, schematic: thumb 2, finger two 1, fingers three to five 2.
Long-finned pilot whale 2-12-8-2-1 (cooper2007 gives 2 to 3, 12 to 13, 8, 2, and 0 to 1). The grey bone of the mole is
the os falciforme, a bone of the wrist (mitgutsch2012). Proportions are approximate and each limb has its own scale.
"""

import math

from _e1_03 import CODE, HAND, RADIUS, ULNA, UPPER, WRIST, Scaled, bone, chain, claw, pebble, swatch, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
TOP = 3.42


def human(c, x):
    bone(c, (x, TOP), (x, 2.42), 0.085, 0.045, UPPER, end2=0.10)
    bone(c, (x - 0.055, 2.37), (x - 0.075, 1.60), 0.036, 0.026, RADIUS, end2=0.058)
    bone(c, (x + 0.06, 2.47), (x + 0.075, 1.63), 0.055, 0.026, ULNA, end2=0.032)
    for dx, dy in ((-0.10, 1.525), (-0.03, 1.53), (0.045, 1.53), (0.105, 1.525)):
        pebble(c, x + dx, dy, 0.034, 0.032)
    for dx, dy in ((-0.115, 1.455), (-0.045, 1.455), (0.025, 1.46), (0.09, 1.455)):
        pebble(c, x + dx, dy, 0.034, 0.032)
    # metacarpal and finger bones: thumb, then fingers two to five
    chain(c, (x - 0.15, 1.42), [-38, -30, -26], [0.17, 0.13, 0.10], 0.030)
    chain(c, (x - 0.085, 1.41), [-9, -8, -8, -8], [0.27, 0.17, 0.10, 0.075], 0.027)
    chain(c, (x - 0.018, 1.41), [-1, -1, -1, -1], [0.27, 0.19, 0.12, 0.08], 0.027)
    chain(c, (x + 0.048, 1.41), [6, 6, 6, 6], [0.24, 0.17, 0.11, 0.08], 0.026)
    chain(c, (x + 0.108, 1.41), [15, 14, 14, 14], [0.21, 0.14, 0.08, 0.07], 0.024)


def bat(c, x):
    # the skin of the wing: along the arm to the thumb, then from finger tip to finger tip, and back to the body
    skin = [(x - 0.04, TOP + 0.02), (x - 0.10, 3.05), (x - 0.16, 2.55), (x - 0.21, 2.0), (x - 0.25, 1.62), (x - 0.20, 1.2),
            (x - 0.17, 0.80), (x - 0.06, 0.56), (x + 0.09, 0.62), (x + 0.20, 0.79), (x + 0.44, 0.84), (x + 0.58, 1.06),
            (x + 0.84, 1.24), (x + 0.80, 1.55), (x + 0.66, 1.95), (x + 0.60, 2.45), (x + 0.42, 2.95), (x + 0.12, 3.33)]
    c.spline(skin, color="light", width=0.8, closed=True, fill=tint("muted", 0.9))
    bone(c, (x, TOP), (x - 0.02, 2.72), 0.055, 0.028, UPPER)
    bone(c, (x - 0.045, 2.68), (x - 0.115, 1.66), 0.036, 0.026, RADIUS, end2=0.042)
    bone(c, (x + 0.02, 2.72), (x - 0.055, 2.05), 0.030, 0.008, ULNA, end2=0.007)
    for dx, dy in ((-0.145, 1.60), (-0.085, 1.60), (-0.12, 1.545), (-0.06, 1.55)):
        pebble(c, x + dx, dy, 0.030, 0.027)
    e = chain(c, (x - 0.165, 1.585), [-75, -62], [0.09, 0.09], 0.017)
    e = chain(c, e, [-50], [0.06], 0.014)
    claw(c, e, -20, 0.075, 0.014)
    chain(c, (x - 0.135, 1.51), [-3, -3], [0.55, 0.06], 0.013)
    chain(c, (x - 0.105, 1.505), [5, 3, 1], [0.56, 0.22, 0.18], 0.014)
    chain(c, (x - 0.070, 1.515), [27, 33, 40], [0.52, 0.17, 0.14], 0.013)
    chain(c, (x - 0.040, 1.53), [62, 72, 88], [0.50, 0.20, 0.16], 0.013)


def whale(c, x):
    skin = [(x - 0.17, TOP - 0.02), (x - 0.27, 2.9), (x - 0.30, 2.3), (x - 0.20, 1.7), (x + 0.02, 1.1), (x + 0.38, 0.52),
            (x + 0.44, 0.56), (x + 0.33, 1.05), (x + 0.27, 1.6), (x + 0.33, 2.1), (x + 0.34, 2.55), (x + 0.23, 3.0),
            (x + 0.17, TOP - 0.02)]
    c.spline(skin, color="light", width=0.8, closed=True, fill=tint("muted", 0.9))
    bone(c, (x, TOP), (x - 0.01, 3.02), 0.115, 0.085, UPPER, end2=0.11)
    bone(c, (x - 0.085, 2.98), (x - 0.115, 2.56), 0.068, 0.06, RADIUS, end2=0.085)
    bone(c, (x + 0.075, 2.98), (x + 0.095, 2.60), 0.055, 0.045, ULNA, end2=0.068)
    for dx, dy, r in ((-0.155, 2.49, 0.040), (-0.065, 2.485, 0.042), (0.03, 2.51, 0.044), (0.125, 2.53, 0.040),
                      (-0.10, 2.405, 0.038), (-0.01, 2.41, 0.038)):
        pebble(c, x + dx, dy, r, r * 0.9)
    chain(c, (x - 0.185, 2.43), [-12, -4, 2], [0.12, 0.08, 0.06], 0.026)
    # finger two: the bone of the hand and twelve finger bones, along the front edge
    angles = [-3, 1, 5, 9, 13, 16, 19, 22, 25, 28, 30, 32, 34]
    sizes = [0.19, 0.17, 0.155, 0.14, 0.13, 0.12, 0.115, 0.105, 0.10, 0.09, 0.08, 0.07, 0.06]
    chain(c, (x - 0.115, 2.35), angles, sizes, 0.036, gap=0.016, taper=0.955)
    chain(c, (x - 0.005, 2.36), [5, 7, 9, 11, 13, 15, 17, 19, 21], [0.18, 0.15, 0.13, 0.12, 0.105, 0.09, 0.08, 0.065, 0.055],
          0.034, gap=0.016, taper=0.945)
    chain(c, (x + 0.085, 2.42), [16, 14, 12], [0.14, 0.11, 0.08], 0.030)
    chain(c, (x + 0.165, 2.47), [32, 28], [0.09, 0.06], 0.026)


def mole(c, x):
    c = Scaled(c, (x, TOP), 1.28)
    # a short, broad bone of the upper arm
    pts = [(x - 0.10, TOP), (x + 0.08, TOP + 0.01), (x + 0.22, TOP - 0.07), (x + 0.19, TOP - 0.20), (x + 0.09, TOP - 0.29),
           (x + 0.12, TOP - 0.40), (x + 0.21, TOP - 0.50), (x + 0.12, TOP - 0.57), (x - 0.06, TOP - 0.57),
           (x - 0.20, TOP - 0.50), (x - 0.11, TOP - 0.40), (x - 0.10, TOP - 0.29), (x - 0.22, TOP - 0.19),
           (x - 0.21, TOP - 0.06)]
    c.spline(pts, color=UPPER, width=0.6, closed=True, fill=tint(UPPER, 0.45))
    bone(c, (x - 0.07, 2.79), (x - 0.10, 2.13), 0.055, 0.035, RADIUS, end2=0.075)
    bone(c, (x + 0.22, 3.02), (x + 0.075, 2.15), 0.075, 0.032, ULNA, end2=0.05)
    for dx, dy in ((-0.165, 2.05), (-0.07, 2.045), (0.025, 2.045), (0.115, 2.06), (-0.19, 1.96), (-0.10, 1.95),
                   (-0.01, 1.95), (0.08, 1.96), (0.16, 1.98)):
        pebble(c, x + dx, dy, 0.042, 0.038)
    # the sickle bone beside the thumb: a bone of the wrist, not a finger
    sick = [(x - 0.22, 2.06), (x - 0.31, 1.95), (x - 0.38, 1.76), (x - 0.40, 1.56), (x - 0.37, 1.55), (x - 0.33, 1.72),
            (x - 0.26, 1.88), (x - 0.21, 1.98)]
    c.spline(sick, color="muted", width=0.7, closed=True, fill=tint("muted", 0.55))
    for dx, a, sizes, cl in ((-0.19, -22, [0.12, 0.08, 0.10], 0.22), (-0.105, -10, [0.15, 0.07, 0.06, 0.10], 0.28),
                             (-0.012, 0, [0.16, 0.07, 0.06, 0.10], 0.30), (0.082, 10, [0.15, 0.07, 0.06, 0.10], 0.28),
                             (0.165, 24, [0.12, 0.07, 0.05, 0.08], 0.22)):
        e = chain(c, (x + dx, 1.90), a, sizes, 0.038, gap=0.010, taper=0.96)
        claw(c, e, a, cl, 0.032)


NAMES = (("human", 0.62), ("bat", 1.90), ("pilot whale", 3.32), ("mole", 4.68))
LEGEND = (("upper arm bone", UPPER, 0.10, 0.22), ("radius", RADIUS, 1.72, 0.22), ("ulna", ULNA, 3.60, 0.22),
          ("wrist bones", WRIST, 0.10, 0.02), ("hand and finger bones", HAND, 1.72, 0.02),
          ("a bone of the mole only", "muted", 3.60, 0.02))


@figure("e1-03-forelimb-bones", size=(W, 3.6), aspect="equal",
        alt="Four drawings of front limbs side by side, each from the shoulder at the top to the finger tips at the bottom, "
            "with the thumb side on the left. In each limb one bone of the upper arm is followed by two bones of the lower "
            "arm, the radius and the ulna, then small wrist bones, then the bones of the hand and five fingers, and each kind "
            "of bone has the same colour in all four. The human arm is long and slender. The bat has a thin ulna that ends "
            "half way down, a short thumb with a claw, and four long thin fingers inside a sheet of skin. The pilot whale has "
            "short wide arm bones and a paddle in which the second finger is a row of thirteen bones. The mole has a short "
            "broad upper arm bone, five short fingers with large claws, and an extra grey sickle-shaped bone beside the "
            "thumb.")
def forelimb_bones(c):
    c.view(0, W, -0.06, 3.48)
    human(c, 0.62)
    bat(c, 1.72)
    whale(c, 3.30)
    mole(c, 4.68)
    for name, x in NAMES:
        c.text((x, 0.50), name, pos="below", color="ink")
    for name, col, x, y in LEGEND:
        swatch(c, x, y, col)
        c.text((x + 0.07, y), name, pos="right", color="ink")
