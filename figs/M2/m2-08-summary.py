"""M2, Chapter 8, fig:m2-08-summary. The chapter on one line."""

from _m2_08 import carbon, coin, inch, lines, square, sugar, turn
from bhb.figlib import figure


@figure(
    "m2-08-summary",
    size=(5.3, 2.3),
    alt=(
        "In the middle a ring of three arrows that turns clockwise, with the words 3 turns. From the left three full discs, three"
        " carbon dioxides, come in. From below nine ATP and six NADPH come in. To the right one chain of three discs leaves, and"
        " from there one arrow leads to sucrose and one to starch."
    ))
def summary(c):
    inch(c)
    for k in range(3):
        carbon(c, (0.0 + 0.2 * k, 0.0), True, 0.08)
    c.label((0.2, -0.12), r"3\,\mathrm{CO_{2}}", pos="below")
    c.path([(0.55, 0), (1.05, 0)], color="accent", width=1.8, arrow="->")
    for a in (170, 50, -70):
        turn(c, 1.85, 0, 0.62, a, a - 104, width=2.2)
    c.text((1.85, 0), "3 turns")
    coin(c, (1.35, -1.12), 3, r=0.095, word=None)
    c.label((1.47, -1.12), r"9\,\mathrm{ATP}", pos="right")
    square(c, (2.15, -1.12), cut=True, r=0.08, word=None)
    c.label((2.25, -1.12), r"6\,\mathrm{NADPH}", pos="right")
    c.path([(1.85, -0.98), (1.85, -0.72)], arrow="->", width=1.6)
    c.path([(2.6, 0), (3.05, 0)], color="accent", width=1.8, arrow="->")
    sugar(c, 3.22, 0, 3, hot=(1,), tail=True, step=0.2, r=0.08)
    lines(c, (3.45, -0.27), "one triose|phosphate")
    c.path([(4.0, 0.08), (4.42, 0.38)], width=1.4, arrow="->")
    c.path([(4.0, -0.08), (4.42, -0.38)], width=1.4, arrow="->")
    c.text((4.46, 0.4), "sucrose", pos="right")
    c.text((4.46, -0.4), "starch", pos="right")
