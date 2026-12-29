"""F6, Chapter 12, fig:f6-12-rule (01-a-rule-for-one-square.md). Four squares, their neighbours, and what they are next."""

from _f6_12 import LIVE, say, square, w
from bhb.figlib import figure

W, H = w(1), 2.92
S = 0.30
CASES = [  # nine squares from the top left, the middle one is the square of the question
    (".#...#...", "one neighbour,", "empty"),
    ("#..##..#.", "three neighbours,", "alive"),
    ("##..##.#.", "four neighbours,", "empty"),
    ("#.#....#.", "three neighbours,", "alive"),
]
CASES[0] = ("....#...#", "one neighbour,", "empty")


@figure("f6-12-rule", size=(W, H), aspect="equal",
        alt="Four patches of three by three squares, each with an arrow down to one square. A living square with "
            "one living neighbour becomes empty, with three it stays alive, with four it becomes empty. An empty "
            "square with three comes alive.")
def rule(c):
    c.view(0, W, 0, H)
    gap = (W - 0.24 - 4 * 3 * S) / 3
    for k, (patch, words, after) in enumerate(CASES):
        x0, y0, n = 0.12 + k * (3 * S + gap), 1.46, 0
        for i, ch in enumerate(patch):
            x, y = x0 + (i % 3) * S, y0 + (2 - i // 3) * S
            square(c, x, y, S, fill=LIVE if ch == "#" else "white")
            if ch == "#" and i != 4:
                n += 1
                say(c, x + S / 2, y + S / 2, r"\textbf{" + str(n) + "}", color="white")
        square(c, x0 + S, y0 + S, S, fill=None, color="accent", width=2.2)
        mid = x0 + 1.5 * S
        now = "alive now" if patch[4] == "#" else "empty now"
        say(c, mid, 2.56, now)
        c.arrow((mid, 1.38), (mid, 1.02), width=1.3)
        square(c, x0 + S, 0.62, S, fill=LIVE if after == "alive" else "white", color="accent", width=2.2)
        say(c, mid, 0.43, words)
        say(c, mid, 0.23, "then " + after)
