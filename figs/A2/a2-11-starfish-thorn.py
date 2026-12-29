"""A2, Chapter 11, fig:a2-11-starfish-thorn (Section 4). A larva with a thorn, in the evening and the next morning."""

import math

from _a2_11 import draw_larva, larva, lead, loose, say, thorn, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 2
W, H = w(1), 2.95
S, X, Y = 1.10, 1.08, 1.32
TIP = (X + 0.36, Y - 0.24)
SPOTS = [(-0.30, 0.42), (-0.17, 0.62), (0.18, 0.60), (0.32, 0.36), (0.36, 0.06), (-0.34, 0.08), (-0.34, -0.22), (0.26, -0.50), (-0.18, -0.54), (0.06, -0.63), (-0.30, -0.42), (-0.60, 0.26), (0.60, 0.25), (0.0, 0.58)]


def crowd():
    """Places close round the tip of the thorn."""
    out = []
    for r, n in ((0.095, 6), (0.185, 10), (0.275, 7)):
        for k in range(n):
            g = math.radians(40 + (360 - 25) * (k + 0.5) / n + 8 * (n % 3))
            out.append((TIP[0] + r * math.cos(g), TIP[1] + r * 0.92 * math.sin(g)))
    return out


@figure("a2-11-starfish-thorn", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Two drawings of the same clear larva of a starfish with wavy arms, a gut in the middle and loose cells under its skin. Left, in the evening: a thorn has gone in at one side, and the loose cells are "
            "scattered in the body. Right, the next morning: a dense crowd of cells lies round the tip of the thorn, and few are left elsewhere.")
def larvae(a, b):
    for c, words in ((a, "evening"), (b, "next morning")):
        c.view(0, 2.55, 0, 2.60)
        c.caption = words
        draw_larva(c, X, Y, S)
    thorn(a, *TIP, 0.98, -9)
    for k, (u, v) in enumerate(SPOTS):
        loose(a, X + S * u, Y + S * v, 0.042, k)
    say(a, 2.53, 2.42, "loose cells", pos="left")
    lead(a, (2.00, 2.32), (X + S * 0.22, Y + S * 0.62))
    say(a, 2.53, 0.38, "thorn", pos="left")
    lead(a, (2.32, 0.52), (2.22, 0.88))
    say(a, 0.02, 0.10, "gut", pos="right")
    lead(a, (0.20, 0.22), (X - 0.12, Y - 0.24))
    thorn(b, *TIP, 0.98, -9)
    for k, (u, v) in enumerate(crowd()):
        loose(b, u, v, 0.050, 40 + k)
    for k in (1, 6, 11):
        loose(b, X + S * SPOTS[k][0], Y + S * SPOTS[k][1], 0.042, k)
    say(b, 2.53, 2.42, "crowd", pos="left")
    lead(b, (2.28, 2.30), (TIP[0] + 0.20, TIP[1] + 0.22))
