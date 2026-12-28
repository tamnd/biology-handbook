"""L5, Chapter 5, fig:l5-05-two-pictures (05-i-do-not-know.md). Two pictures: one that carries a name of a species, and one that does not."""

import numpy as np

from _l5_05 import CODE, FAINT, PALE, closed, curve_leaf, hoverfly, oval, put, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75
FRAMES = [(0.10, 2.52), (2.77, 5.19)]
Y0, Y1 = 0.66, H - 0.08


@figure("l5-05-two-pictures", size=(W, H), aspect="equal",
        alt="Two drawn frames, like photographs. Left frame, a name is possible: a hoverfly from above, large, with one pair of wings, short stubs, large eyes and double "
            "dark bands. Below it: marmalade hoverfly, step 3. Right frame, no name is possible: a small dark insect from behind, half behind a petal, blurred, its wings "
            "folded into one dark shape. Below it: an insect, step 3; bee or fly, step 0.")
def two_pictures(c):
    c.view(0, W, 0, H)
    for x0, x1 in FRAMES:
        c.polygon([(x0, Y0), (x1, Y0), (x1, Y1), (x0, Y1)], fill="white", color="ink", width=1.6)
        c.polygon([(x0 + 0.07, Y0 + 0.07), (x1 - 0.07, Y0 + 0.07), (x1 - 0.07, Y1 - 0.07), (x0 + 0.07, Y1 - 0.07)], fill=FAINT, color="muted", width=0.6)
    a = sum(FRAMES[0]) / 2
    mid = (Y0 + Y1) / 2
    c.polygon(curve_leaf((a - 1.02, mid - 0.62), (a + 1.02, mid + 0.58), 1.10), fill="white", color="muted", width=0.9)
    c.path([(a - 1.02, mid - 0.62), (a + 1.02, mid + 0.58)], color="muted", width=0.7)
    hoverfly(c, put(a, mid + 0.02, 1.22, -12), 1.35)
    say(c, a, 0.47, "marmalade hoverfly")
    say(c, a, 0.27, "step 3")
    b = sum(FRAMES[1]) / 2
    # the insect, small: the same outline again and again, from wide and pale to narrow and dark, so that it has no edge
    body = closed((0.0, 0.42), (0.16, 0.34), (0.22, 0.10), (0.30, -0.20), (0.18, -0.44), (0.0, -0.50), (-0.18, -0.44), (-0.30, -0.20), (-0.22, 0.10), (-0.16, 0.34))
    for s, k in zip(np.linspace(0.92, 0.54, 9), np.linspace(0.84, 0.22, 9), strict=True):
        c.polygon(put(b + 0.10, mid + 0.18, s, 24)(body), fill=tint("ink", k), color=None)
    for i, (ang, long, wide) in enumerate(((205, 0.95, 0.40), (335, 1.05, 0.42), (270, 0.78, 0.44), (237, 0.86, 0.40), (303, 0.88, 0.40))):
        t = np.deg2rad(ang)
        base = np.array([b + 0.02, mid - 0.08])
        c.polygon(curve_leaf(base, base + long * np.array([np.cos(t), np.sin(t)]) * [1, 0.92], wide), fill="white" if i % 2 else PALE, color="muted", width=0.9)
    say(c, b, 0.47, "an insect: step 3")
    say(c, b, 0.27, "bee or fly: step 0")
