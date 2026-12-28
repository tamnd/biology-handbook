"""A1, Chapter 2, fig:a1-02-key-ten (section 7). A key of nine yes or no questions for ten animals. The longest path has four questions."""

from _a1_02 import beetle, earthworm, fish, flatworm, jellyfish, roundworm, say, snail, spider, sponge, starfish, w
from bhb.figlib import figure

W, H = w(1), 3.55
ROWS = [("beetle", beetle, 0.32), ("spider", spider, 0.32), ("snail", snail, 0.32), ("fish", fish, 0.40), ("earthworm", earthworm, 0.44), ("flatworm", flatworm, 0.42),
        ("roundworm", roundworm, 0.42), ("starfish", starfish, 0.32), ("jellyfish", jellyfish, 0.29), ("sponge", sponge, 0.34)]
STEP = 0.325
TIP = 4.02
XS = (0.46, 1.45, 2.44, 3.42)
KEY = ("front end?", ("hard parts?", ("jointed legs?", ("six legs?", 0, 1), ("shell outside?", 2, 3)), ("rings?", 4, ("flat?", 5, 6))), ("even all round?", ("five arms?", 7, 8), 9))


def row(k):
    return H - 0.18 - STEP * k


@figure("a1-02-key-ten", size=(W, H), aspect="equal",
        alt="A key that runs from left to right. The first question is: front end? Yes leads to: hard parts? Yes leads to: jointed legs? Yes leads to: six legs?, "
            "which separates the beetle from the spider. No leads to: shell outside?, which separates the snail from the fish. No hard parts leads "
            "to: rings?, with yes for the earthworm and no for: flat?, which separates the flatworm from the roundworm. No front end leads to: even all "
            "round? Yes leads to: five arms?, which separates the starfish from the jellyfish. No leads to the sponge. Solid lines mean yes, dashed lines mean no.")
def key(c):
    c.view(0, W, 0, H)
    asks = []

    def place(node, depth):
        """The height of a node; draws the lines to its two sides."""
        if isinstance(node, int):
            return row(node)
        q, yes, no = node
        a, b = place(yes, depth + 1), place(no, depth + 1)
        y = (a + b) / 2
        x = XS[depth]
        for v, kid, dash in ((a, yes, "solid"), (b, no, "dashed")):
            c.path([(x, y), (x, v), (TIP if isinstance(kid, int) else XS[depth + 1], v)], color="ink", width=1.1, dash=dash)
        asks.append((x, y, q))
        return y

    place(KEY, 0)
    for x, y, q in asks:
        wide = 0.47 if len(q) > 13 else 0.43
        c.rounded_rect(x - wide, y - 0.105, x + wide, y + 0.105, 0.05, fill="white", color="accent", width=1.0)
        say(c, x, y, q)
    for k, (name, icon, s) in enumerate(ROWS):
        icon(c, TIP + 0.26, row(k), s)
        say(c, TIP + 0.52, row(k), name, pos="right")
    c.segment((0.03, 0.11), (0.33, 0.11), color="ink", width=1.1)
    say(c, 0.37, 0.11, "yes", pos="right")
    c.segment((0.90, 0.11), (1.20, 0.11), color="ink", width=1.1, dash="dashed")
    say(c, 1.24, 0.11, "no", pos="right")
