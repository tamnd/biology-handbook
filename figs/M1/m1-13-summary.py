"""M1, Chapter 13, fig:m1-13-summary. The three helpers of the chapter side by side."""

import math

from _m1_13 import RED, blob, card, inch, ion, lines
from bhb.figlib import figure, tint

WIDE, TOP = 1.42, 2.62
ROWS = (("what|it is", 1.42), ("what|it does", 0.86), ("ready|again", 0.30))


def zinc(c, x, y):
    blob(c, x - 0.10, y, 0.78, 0.62)
    ion(c, (x + 0.16, y + 0.01), 0.125)


def nad(c, x, y):
    blob(c, x - 0.42, y, 0.36, 0.50)
    blob(c, x + 0.42, y, 0.36, 0.50, notch="left")
    c.arc((x, y), 0.17, 155, 25, color="ink", width=1.2, arrow="->")
    c.arc((x, y), 0.17, 335, 205, color="ink", width=1.2, arrow="->")
    c.point((x, y + 0.17), color=RED, r=2.4)


def tpp(c, x, y):
    blob(c, x - 0.10, y, 0.78, 0.62)
    c.path([(x + 0.14 + 0.115 * math.cos(math.radians(72 * k)), y + 0.115 * math.sin(math.radians(72 * k))) for k in range(5)],
           closed=True, color="ink", width=0.9, fill=tint("ink", 0.85))
    c.circle((x + 0.255, y), 0.04, fill=RED, color=RED, width=0.5)


@figure("m1-13-summary", size=(5.29, 2.85),
        alt="Three columns. Zinc: a metal ion that stays in the enzyme, pulls at a water molecule, and is ready again"
            " at once. NAD: a coenzyme that comes and goes, carries a hydride, and is put right by a second enzyme."
            " Thiamine diphosphate: a coenzyme that stays, takes an electron pair for a moment, and is put right in the"
            " same pocket.")
def draw(c):
    inch(c)
    for word, y in ROWS:
        lines(c, (0.34, y), word, pos="center", color="muted")
        if y < 1.4:
            c.path([(0.0, y + 0.28), (0.80 + 3 * WIDE + 0.10, y + 0.28)], color="light", width=0.6)
    for k, (name, icon, words) in enumerate((
            ("zinc", zinc, ("a metal ion|that stays", "pulls at|water", "at once")),
            ("NAD", nad, ("a coenzyme that|comes and goes", "carries|a hydride", "in a second|enzyme")),
            ("thiamine diphosphate", tpp, ("a coenzyme|that stays", "takes an|electron pair", "in the same|pocket")))):
        x = 0.78 + WIDE * (k + 0.5) + 0.05 * k
        card(c, x - WIDE / 2, -0.04, x + WIDE / 2, TOP + 0.08)
        icon(c, x, 2.08)
        c.text((x, TOP - 0.05), name, pos="center", size="small")
        for (_, y), w in zip(ROWS, words, strict=True):
            lines(c, (x, y), w, pos="center")
