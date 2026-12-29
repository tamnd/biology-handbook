"""F6, Chapter 11, fig:f6-11-one-hand (02-the-seed-of-the-dice.md). One generator for all peas, or a new one for each."""

from _f6_11 import PCG, box, head, pea, say, seed, w
from bhb.figlib import figure, tint

W, H = w(1), 3.45
X = [1.62, 2.66, 3.70, 4.74]


def kinds(fresh):
    """The first four peas of the seed 2, with one generator or with a new one for each pea."""
    dice, out = PCG(2), []
    for _ in X:
        if fresh:
            dice = PCG(2)
        out.append(dice.chance() < 0.25)
    return out


@figure("f6-11-one-hand", size=(W, H), aspect="equal",
        alt="Two rows with four boxes each. In the upper row a seed with the number 2 stands at the left, and arrows lead from it through the boxes state 1, state 2, state 3 and state 4. Below them hang a wrinkled, a round, a round and a wrinkled pea. In the "
            "lower row a seed with the number 2 stands above each box, each box holds state 1, and below each hangs a wrinkled pea.")
def one_hand(c):
    c.view(0, W, 0, H)
    assert kinds(False) == [True, False, False, True] and kinds(True) == [True] * 4
    head(c, 0.06, 3.30, "one generator, made before the loop", pos="right")
    y = 2.72
    seed(c, 0.46, y, 0.44, "2")
    c.arrow((0.72, y), (X[0] - 0.40, y), width=1.2)
    for i, x in enumerate(X):
        say_state(c, x, y, i + 1)
        if i:
            c.arrow((X[i - 1] + 0.36, y), (x - 0.38, y), width=1.2)
        c.arrow((x, y - 0.17), (x, y - 0.42), width=1.0)
        pea(c, x, y - 0.60, 0.15, wrinkled=kinds(False)[i], seed=i + 1)
    c.segment((0.06, 1.88), (W - 0.06, 1.88), color="muted", width=0.6)
    head(c, 0.06, 1.70, "a new generator in each round", pos="right", color="accent")
    y = 0.78
    for i, x in enumerate(X):
        seed(c, x, y + 0.55, 0.40, "2")
        c.arrow((x, y + 0.40), (x, y + 0.18), width=1.0)
        say_state(c, x, y, 1)
        c.arrow((x, y - 0.17), (x, y - 0.38), width=1.0)
        pea(c, x, y - 0.55, 0.15, wrinkled=kinds(True)[i], seed=1)


def say_state(c, x, y, n):
    c.polygon([(x - 0.34, y - 0.15), (x + 0.34, y - 0.15), (x + 0.34, y + 0.15), (x - 0.34, y + 0.15)], fill=tint("ink", 0.93), color="ink", width=1.1)
    say(c, x, y, "state " + str(n))
