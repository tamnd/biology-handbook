"""F4, Chapter 9, fig:chapter-map. The path of the chapter: the labels are ours to swap under the null, pick a
statistic, build the null by shuffling, read the p value off the tail, then see how many shuffles you need.
"""

from _f4_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

S = 1.6          # the icons are drawn in a circle of radius 0.33, then made this much larger


def swap_icon(c, x, y):
    c.point((x - S * 0.16, y + S * 0.08), r=1.3, hollow=True)
    c.point((x + S * 0.16, y - S * 0.08), r=1.3)
    c.path([(x - S * 0.12, y + S * 0.14), (x + S * 0.12, y + S * 0.14)], color="accent", width=0.8, arrow="->")
    c.path([(x + S * 0.12, y - S * 0.14), (x - S * 0.12, y - S * 0.14)], color="accent", width=0.8, arrow="->")


def gap_icon(c, x, y):
    c.segment((x - S * 0.18, y + S * 0.16), (x + S * 0.18, y + S * 0.16), width=0.9)
    c.segment((x - S * 0.18, y - S * 0.16), (x + S * 0.18, y - S * 0.16), width=0.9)
    c.path([(x, y + S * 0.16), (x, y - S * 0.16)], color="accent", width=1.0, arrow="<->")


def cards_icon(c, x, y):
    c.rounded_rect(x - S * 0.2, y - S * 0.14, x + S * 0.04, y + S * 0.14, S * 0.03, color="muted", width=0.8, fill=tint("ink", 0.95))
    c.rounded_rect(x - S * 0.1, y - S * 0.14, x + S * 0.14, y + S * 0.14, S * 0.03, color="muted", width=0.8, fill=tint("ink", 0.9))
    c.rounded_rect(x, y - S * 0.14, x + S * 0.24, y + S * 0.14, S * 0.03, width=0.9)


def tail_icon(c, x, y):
    for k, h in enumerate((0.1, 0.2, 0.32, 0.2, 0.1)):
        bx = x + S * (0.1 * k - 0.2)
        c.polygon([(bx - S * 0.04, y - S * 0.16), (bx + S * 0.04, y - S * 0.16), (bx + S * 0.04, y + S * (h - 0.16)), (bx - S * 0.04, y + S * (h - 0.16))],
                  color="accent" if k == 4 else "ink", width=0.8, fill=tint("accent", 0.55) if k == 4 else None)


def settle_icon(c, x, y):
    c.segment((x - S * 0.22, y), (x + S * 0.22, y), color="muted", width=0.8, dash="dotted")
    for dx, dy in [(-0.18, 0.12), (-0.06, -0.1), (0.06, 0.05), (0.18, -0.02)]:
        c.point((x + S * dx, y + S * dy), r=1.0, color="accent")


STOPS = [
    (swap_icon, "1", ["The labels", "are arbitrary"]),
    (gap_icon, "2", ["Choose a", "statistic"]),
    (cards_icon, "3", ["Build the null", "by shuffling"]),
    (tail_icon, "4", ["Read the", "p value"]),
    (settle_icon, "5", ["How many", "shuffles"]),
]


@figure("f4-09-chapter-map", size=(w(0.9), 2.1),
        alt="A path with five stops, left to right, each with a number and a small icon. One, the labels are"
            " arbitrary, an open circle and a filled circle with arrows swapping them. Two, choose a statistic, two"
            " level lines with an up-and-down arrow for the gap between them. Three, build the null by shuffling, a"
            " small deck of cards. Four, read the p value, a small mound of bars with the low bar at the far right"
            " shaded. Five, how many shuffles, scattered dots settling onto a dotted level. The chapter moves from the idea under the"
            " null to the statistic, the null distribution, the p value, and the number of shuffles to run.")
def chapter_map(c):
    c.path([(0.2, 0), (9.8, 0)], color="muted", width=1.2, arrow="->")
    for k, (icon, num, title) in enumerate(STOPS):
        x = 1.0 + 2.0 * k
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 1.12), 0.33 * S, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 1.12)
        c.text((x, 0.1), num, pos="above", size="footnotesize", color="mutedtext")
        for j, words in enumerate(title):
            c.text((x, -0.12 - 0.34 * j), words, pos="below", size="footnotesize")
