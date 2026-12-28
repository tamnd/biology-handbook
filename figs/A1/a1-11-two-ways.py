"""A1, Chapter 11, fig:a1-11-two-ways (section 5). A shield bug without a pupa and a ladybird with a pupa, in four steps."""

import numpy as np

from _a1_11 import bug_eggs, curve, egg_group, grub, ladybird_side, line, nymph, padded, put, round_pupa, say, shield_bug, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = w(1), 2.72
LEAF = tint("ink", 0.80)


def leaf(c, y=-0.56):
    p = curve([(-0.60, y - 0.02), (0.0, y), (0.60, y - 0.03)], 40)
    c.polygon(sh.tube(p, 0.03 + 0.07 * np.sin(np.linspace(0, np.pi, 40))), fill=LEAF, color="ink", width=0.7)


@figure("a1-11-two-ways", size=(W, H), aspect="equal", panels=PANELS, cols=4,
        alt="Four panels, with a shield bug above and a ladybird below. Panel a: a group of round eggs above, and upright eggs on a leaf below. Panel b: above a round "
            "young bug with six legs, below a long larva with six legs. Panel c: above a bug with two short coloured wing pads on its back, below a rounded pupa "
            "that is fixed to a leaf. Panel d: above the winged bug, below the ladybird.")
def two_ways(a, b, d, e):
    for c in (a, b, d, e):
        c.view(-0.62, 0.62, -0.72, 1.26)
        leaf(c)
    bug_eggs(a, put(0, 0.56, 0.85))
    egg_group(a, put(0, -0.53, 0.70), 6)
    nymph(b, put(0, 0.54, 0.62))
    grub(b, put(0, -0.36, 0.92))
    padded(d, put(0, 0.54, 0.80))
    round_pupa(d, put(0, -0.38, 0.72))
    shield_bug(e, put(0, 0.54, 0.92))
    ladybird_side(e, put(-0.02, -0.43, 0.80))
    say(a, -0.62, 1.12, "shield bug", pos="right")
    say(a, -0.62, -0.06, "ladybird", pos="right")
    a.caption = "egg"
    b.caption = "young"
    d.caption = "before the adult"
    e.caption = "adult"
