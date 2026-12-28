"""L5, Chapter 9, fig:l5-09-walk-strip (02-a-walk-becomes-a-row.md). One round of a walk from above, and the row that stays.

The feet follow one rule: a hind foot lands E behind the front foot of its side, and a front foot lands one stride S
ahead of its old place. The order is left hind, left fore, right hind, right fore."""

from _l5_09 import PALE, body_above, head, put, say, w
from bhb.figlib import figure, tint

PANELS = 5                # one strip for each step of mech:l5-09-walk-to-row
W, H = w(1), 3.5
S, E, SIDE = 1.30, 0.17, 0.195
RED = "accent"
X = 2.42                  # the first place of the left front foot
ROW = 0.68
R = 0.045


def foot(c, x, y, fore, color="ink"):
    if fore:
        c.circle((x, y), R - 0.004, color=color, width=1.6, fill="white", n=24)
    else:
        c.circle((x, y), R + 0.008, color=None, fill=color, n=24)
    for u, v in ((0.062, 0.042), (0.080, 0.0), (0.062, -0.042)):       # the toes point the way
        c.circle((x + u, y + v), 0.014, color=None, fill=color, n=10)


@figure("l5-09-walk-strip", size=(W, H), aspect="equal",
        alt="Five strips from above. In strips 1 to 4 a dog walks to the right, and in each strip one foot has moved: left hind, left fore, right hind, right fore. "
            "In strip 5 the dog is gone. Pairs of prints lie left and right in turn, and a bar marks one stride.")
def walk_strip(c):
    c.view(0, W, 0, H)
    feet = {"lf": X, "rf": X + S / 2, "lh": X - S - E, "rh": X - S / 2 - E}
    left = []                                       # the prints that stay: (x, side, fore)
    moves = [("lh", "left hind"), ("lf", "left fore"), ("rh", "right hind"), ("rf", "right fore")]
    for k, (one, name) in enumerate(moves):
        y = H - 0.33 - ROW * k
        old = feet[one]
        side = 1 if one[0] == "l" else -1
        new = feet[one[0] + "f"] - E if one[1] == "h" else old + S
        left.append((old, side, one[1] == "f"))
        feet[one] = new
        if k:
            c.segment((0.02, y + ROW / 2), (W - 0.02, y + ROW / 2), color=PALE, width=0.8)
        head(c, 0.06, y, str(k + 1), pos="right")
        say(c, 0.24, y, name, pos="right")
        mid = sum(feet.values()) / 4
        body_above(c, put(mid + 0.12, y, 1.45), fill=tint("ink", 0.88), color="muted", width=0.8, tail=0.30, ears="hang")
        for x, s, fore in left:
            if x > 1.05:
                foot(c, x, y + s * SIDE, fore, color=tint("ink", 0.72))
        for f, x in feet.items():
            foot(c, x, y + (1 if f[0] == "l" else -1) * SIDE, f[1] == "f", color=RED if f == one else "ink")
    y = H - 0.33 - ROW * 4
    c.segment((0.02, y + ROW / 2), (W - 0.02, y + ROW / 2), color=PALE, width=0.8)
    head(c, 0.06, y, "5", pos="right")
    say(c, 0.24, y, "the row", pos="right")
    for n in range(-1, 6):
        x = X + n * S / 2
        s = 1 if n % 2 == 0 else -1
        if x < W - 0.1:
            foot(c, x, y + 0.08 + s * SIDE * 0.7, True)
            foot(c, x - E, y + 0.08 + s * SIDE * 0.7, False)
    b = y - 0.24
    c.segment((X, b), (X + S, b), width=1.4)
    for x in (X, X + S):
        c.segment((x, b - 0.05), (x, b + 0.05), width=1.1)
    say(c, X + S + 0.06, b, "one stride", pos="right")
