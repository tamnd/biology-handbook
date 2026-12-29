"""F9, Chapter 10, fig:bodies-used-across-scales. Six levels from the cell to the world, with what each has to do with
consent. A picture of the text, not to scale.
"""

from _f9_10 import CODE, box, dish, w, words  # noqa: F401
from bhb.figlib import figure

STEP = 0.56


def person_icon(c, x, y):
    box(c, x - 0.1, y - 0.1, x + 0.1, y + 0.1)


def family_icon(c, x, y):
    c.path([(x - 0.17, y - 0.1), (x, y + 0.12), (x + 0.17, y - 0.1)], closed=True, color="muted", width=0.8)
    for dx, dy in ((-0.17, -0.1), (0.0, 0.12), (0.17, -0.1)):
        box(c, x + dx - 0.07, y + dy - 0.07, x + dx + 0.07, y + dy + 0.07, fill="white")


def community_icon(c, x, y):
    for i in range(4):
        for j in range(3):
            px, py = x - 0.18 + 0.12 * i, y - 0.12 + 0.12 * j
            box(c, px - 0.035, py - 0.035, px + 0.035, py + 0.035, width=0.8)


def state_icon(c, x, y):
    box(c, x - 0.14, y - 0.19, x + 0.14, y + 0.19)
    for k in range(3):
        c.segment((x - 0.08, y + 0.11 - 0.07 * k), (x + 0.08, y + 0.11 - 0.07 * k), color="muted", width=0.7)
    c.circle((x, y - 0.11), 0.045, color="ink", width=0.8)


def world_icon(c, x, y):
    c.circle((x, y), 0.18, color="ink", width=1.6)


LEVELS = [
    (lambda c, x, y: dish(c, x, y, r=0.17), "cell", "a sample outlives the person"),
    (person_icon, "person", "can say yes, no, or stop"),
    (family_icon, "family", "shares genes and memory"),
    (community_icon, "community", ("carries the burden,", "and the mistrust")),
    (state_icon, "state", "pays, orders, forbids"),
    (world_icon, "world", ("declarations that", "all doctors can read")),
]


@figure("f9-10-bodies-used-across-scales", size=(w(1), 3.35), aspect="equal",
        alt="A ladder of six levels from bottom to top, each with a small drawing, a name and one line of text. The "
            "cell, a round dish: a sample outlives the person. The person, one plain box: can say yes, no, or stop. "
            "The family, three linked boxes: shares genes and memory. The community, a group of small boxes: carries "
            "the burden, and the mistrust. The state, a page with a seal: pays, orders, forbids. The world, a ring: "
            "declarations that all doctors can read. An arrow on the left side goes up and reads: harm spreads. An "
            "arrow on the right side goes down and reads: a rule must reach the person.")
def across_scales(c):
    top = 6 * STEP
    c.segment((0.8, 0), (0.8, top), color="ink", width=1.2)
    c.segment((4.4, 0), (4.4, top), color="ink", width=1.2)
    for k, (icon, name, text) in enumerate(LEVELS):
        y = STEP * (k + 0.5)
        c.segment((0.8, STEP * k), (4.4, STEP * k), color="muted", width=0.7)
        icon(c, 1.1, y)
        words(c, 1.38, y, name)
        lines = (text,) if isinstance(text, str) else text
        words(c, 2.45, y + 0.085 * (len(lines) - 1), lines, color="mutedtext", step=0.17)
    c.segment((0.8, top), (4.4, top), color="muted", width=0.7)
    c.segment((0.38, 0.5), (0.38, top - 0.05), color="accent", width=1.4, arrow="->")
    words(c, 0.38, 0.33, ["harm", "spreads"], pos="center", color="accent", step=0.18)
    c.segment((4.86, top - 0.75), (4.86, 0.05), color="ink", width=1.4, arrow="->")
    words(c, 4.86, top - 0.12, ["a rule must", "reach", "the person"], pos="center", step=0.18)
