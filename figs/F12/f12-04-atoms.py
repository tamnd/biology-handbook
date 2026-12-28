"""F12, Chapter 4, fig:f12-04-atoms (05-out-with-the-breath.md). The masses of the starch of one bowl of rice when a body burns it.

Starch is a string of C6H10O5: 162 grams take up 192 grams of oxygen and give 264 grams of carbon dioxide and 90 of water. The breadth of each arrow follows its mass.
"""

from _f12_04 import GOLD, GREEN, SLATE, WATER, arrow, body, bowl, gut, head, lead, put, say, tint, w

from bhb.figlib import figure

W, H = w(1), 3.3
STARCH_IN = 41.7                       # grams in 150 grams of cooked rice
OUT = {"oxygen": 192, "dioxide": 264, "water": 90}
MASS = {k: round(STARCH_IN * v / 162) for k, v in OUT.items()}
assert (round(STARCH_IN), MASS["oxygen"], MASS["dioxide"], MASS["water"]) == (42, 49, 68, 23)
assert 42 + 49 == 68 + 23 == 91
K = 0.0062                             # inches of breadth for one gram


@figure("f12-04-atoms", size=(W, H), aspect="equal",
        alt="A person in the middle. In from the left: 42 grams of starch and 49 grams of oxygen. Out to the right: 68 grams of carbon dioxide with the breath and 23 grams of water. Below, half a gram of fibre. 42 + 49 = 68 + 23.")
def draw(c):
    c.view(0, W, 0, H)
    x, y, s = 2.60, 0.60, 1.70
    q = put(x, y, s)
    body(c, q)
    gut(c, q, s)
    bowl(c, 0.42, 1.02, 0.62, 3)
    arrow(c, 0.92, 1.64, 1.22, 42 * K, tint(GOLD, 0.15))
    head(c, 0.10, 1.90, "42 g", pos="right")
    say(c, 0.10, 1.70, "starch", pos="right")
    arrow(c, 0.92, 2.02, 2.62, 49 * K, tint(SLATE, 0.55))
    head(c, 0.10, 2.72, "49 g", pos="right")
    say(c, 0.10, 2.52, "oxygen", pos="right")
    arrow(c, 3.10, 4.06, 2.62, 68 * K, tint(SLATE, 0.25))
    head(c, 4.10, 2.82, "68 g", pos="right")
    say(c, 4.10, 2.62, "carbon dioxide", pos="right")
    say(c, 4.10, 2.42, "with the breath", pos="right")
    arrow(c, 3.50, 4.06, 1.42, 23 * K, WATER)
    head(c, 4.10, 1.52, "23 g", pos="right")
    say(c, 4.10, 1.32, "water", pos="right")
    c.path([(x, y - 0.04), (x, 0.36)], color=tint(GREEN, 0.0), width=1.8, arrow="->")
    head(c, 3.56, 0.62, "about half a gram", pos="right")
    say(c, 3.56, 0.42, "of fibre goes on", pos="right")
    lead(c, (3.54, 0.50), (x + 0.06, 0.46))
    say(c, x, 0.14, "42 + 49 = 68 + 23")
