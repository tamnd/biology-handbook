"""F7, Chapter 9, fig:f7-09-right-pieces. Right and wrong pieces after rounds 1 to 5, counted from the model."""

from _f7_09 import CODE, NEW, head, inch, rounds, say  # noqa: F401
from bhb.figlib import figure, tint


@figure(
    "f7-09-right-pieces",
    size=(5.3, 3.2),
    alt=(
        "Five groups of small lines, one for each round. Right pieces are full orange lines, all others are pale longer "
        "lines. Round 1: 0 of 2 pieces are right. Round 2: 0 of 4. Round 3: 2 of 8. Round 4: 8 of 16. Round 5: 22 of 32."
    ))
def right_pieces(c):
    inch(c)
    step = 0.066
    for n in range(1, 6):
        x = (n - 1) * 1.05
        kinds = [up.kind == low.kind == "right" for up, low in rounds(n)]
        good, bad = sum(kinds), len(kinds) - sum(kinds)
        for i in range(bad):
            c.segment((x - 0.42, i * step), (x + 0.42, i * step), color=tint("muted", 0.4), width=2.1)
        for i in range(good):
            v = (bad + i) * step + 0.03
            c.segment((x - 0.17, v), (x + 0.17, v), color=NEW, width=2.6)
        head(c, x, -0.2, f"round {n}")
        say(c, x, -0.4, f"{good} of {bad + good}", color=NEW)
    c.segment((-0.42, 1.95), (-0.08, 1.95), color=NEW, width=2.6)
    say(c, 0.08, 1.95, "right in both strands", pos="right", gap=0)
    c.segment((-0.42, 1.7), (0.42, 1.7), color=tint("muted", 0.4), width=2.1)
    say(c, 0.55, 1.7, "too long in one or both", pos="right", gap=0)
