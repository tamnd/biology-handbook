"""M2, Chapter 7, fig:m2-07-order-puzzle. Three cuts in the chain: which carriers are full, which are empty."""

from _m2_07 import RED, card, carrier, cross, inch, lines
from bhb.figlib import figure

NAMES = ["cyt a", "cyt b", "cyt c", "NADH", "Q"]  # in the order of the alphabet: the reader finds the order of the chain
CUTS = [("cut 1", (0, 0, 0, 1, 0)), ("cut 2", (0, 1, 0, 1, 1)), ("cut 3", (1, 1, 1, 1, 1))]
X0, DX, DY = 1.35, 0.78, 0.56


@figure(
    "m2-07-order-puzzle",
    size=(5.3, 2.6),
    alt=(
        "A table with five carriers in the order of the alphabet: cytochrome a, cytochrome b, cytochrome c, NADH, ubiquinone."
        " Three rows for three cuts. Cut 1: NADH is full, the other four are empty. Cut 2: cytochrome b, NADH and ubiquinone"
        " are full, cytochromes a and c are empty. Cut 3: all five are full. Below, five empty places in a row, joined by"
        " arrows, wait for the answer."
    ))
def draw(c):
    inch(c)
    for k, name in enumerate(NAMES):
        x = X0 + DX * k
        words = {"cyt a": r"cyt.\ \textit{a}", "cyt b": r"cyt.\ \textit{b}", "cyt c": r"cyt.\ \textit{c}", "Q": "ubiquinone"}.get(name, name)
        c.text((x + 0.06 * (k == 4), 0.40), words)
    for j, (name, row) in enumerate(CUTS):
        y = -DY * j
        cross(c, (0.05, y), 0.07)
        c.text((0.2, y), name, pos="right", gap=0)
        card(c, X0 - 0.36, y - 0.2, X0 + 4 * DX + 0.36, y + 0.2, color="light", width=0.6)
        for k, full in enumerate(row):
            carrier(c, (X0 + DX * k, y), full, 0.11)
    y = -DY * 3 - 0.08
    lines(c, (0.0, y), "your order", pos="right", align="left", gap=0)
    for k in range(5):
        x = X0 + DX * k
        c.rounded_rect(x - 0.24, y - 0.15, x + 0.24, y + 0.15, 0.04, fill="white", color=RED, width=1.0, dash="dashed")
        if k < 4:
            c.arrow((x + 0.27, y), (x + DX - 0.27, y), width=1.1)
