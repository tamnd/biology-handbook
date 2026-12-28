"""L5, Chapter 11, fig:l5-11-key (04-a-key-for-the-tray.md). The nine steps and ten ends of the key as a tree. The upper line of
each step means yes, as in the table of the section."""

from _l5_11 import CODE, damselfly, dragonfly, flea, head, mayfly, mosquito, oarbug, put, say, slater, snail, w, worm  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.58
ROW, TOP = 0.342, 3.37
ENDS = ["water snail", "mayfly larva", "damselfly larva", "backswimmer", "water boatman", "dragonfly larva", "water flea", "water slater", "mosquito larva", "worm-like animal"]
# step: (depth, height in rows, question, upper child, lower child); a child is a step ("s4") or an end (its row, from 0)
STEPS = {1: (0, 0.5, "hard, coiled shell?", 0, "s2"), 2: (1, 7.5, "jointed legs or rowing arms?", "s4", "s3"),
         3: (2, 8.5, "hangs by its tail?", 8, 9), 4: (2, 5.5, "six legs?", "s6", "s5"), 5: (3, 6.5, "a dot that hops?", 6, 7),
         6: (3, 2.5, "threads or plates at the tail?", "s7", "s8"), 7: (4, 1.5, "thin threads?", 1, 2), 8: (4, 4.5, "hind legs like oars?", "s9", 5),
         9: (5, 3.5, "on its back?", 3, 4)}
RED = {(1, "s2"), (2, "s4"), (4, "s6"), (6, "s8"), (8, 5)}
STOP = 3.11


def xy(step):
    d, row = STEPS[step][:2]
    return 0.14 + 0.34 * d, TOP - ROW * row


@figure("l5-11-key", size=(W, H), aspect="equal",
        alt="A key drawn as a tree from left to right, with nine numbered steps and ten small drawings at the ends. From top to bottom the ends are water snail, mayfly larva,"
            " damselfly larva, backswimmer, water boatman, dragonfly larva, water flea, water slater, mosquito larva and worm-like animal. The path 1, 2, 4, 6, 8 to the dragonfly"
            " larva is red.")
def key(c):
    c.view(0, W, 0, H)
    for red in (False, True):
        for n, (_, _, _, up, low) in STEPS.items():
            x, y = xy(n)
            for child in (up, low):
                if ((n, child) in RED) != red:
                    continue
                b = xy(int(child[1:])) if isinstance(child, str) else (STOP, TOP - ROW * child)
                c.path([(x, y), (x, b[1]), b], color="accent" if red else "muted", width=2.2 if red else 1.2)
    path = {a for a, _ in RED}
    for n, (_, _, words, _, _) in STEPS.items():
        x, y = xy(n)
        c.circle((x, y), 0.105, fill="white", color="accent" if n in path else "ink", width=1.2)
        say(c, x, y, str(n))
        say(c, x + 0.15, y, words, "right")
    for i, name in enumerate(ENDS):
        say(c, 3.74, TOP - ROW * i, name, "right", "accent" if i == 5 else "ink")
    y = lambda i: TOP - ROW * i
    X = 3.44
    snail(c, put(X, y(0), 0.40), 0.7)
    mayfly(c, put(X - 0.02, y(1), 0.44, -90), 0.6)
    damselfly(c, put(X - 0.01, y(2), 0.46, -90), 0.6)
    oarbug(c, put(X, y(3) - 0.04, 0.36), True, False, 0.7)
    oarbug(c, put(X, y(4) + 0.04, 0.36), False, False, 0.7)
    dragonfly(c, put(X, y(5), 0.42, -90), 0.7)
    flea(c, put(X, y(6) - 0.01, 0.29), 0.5)
    slater(c, put(X - 0.02, y(7), 0.38, -90), 0.6)
    mosquito(c, put(X, y(8), 0.36, 40), 0.5)
    worm(c, put(X, y(9), 0.42), 0.8)
