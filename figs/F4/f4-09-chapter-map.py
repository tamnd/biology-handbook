"""F4, Chapter 9, fig:chapter-map. The path of the chapter: the labels are ours to swap under the null, pick a
statistic, build the null by shuffling, read the p value off the tail, then see how many shuffles you need.
"""

from _f4_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def swap_icon(c, x, y):
    c.point((x - 0.16, y + 0.08), r=1.3, hollow=True)
    c.point((x + 0.16, y - 0.08), r=1.3)
    c.path([(x - 0.12, y + 0.14), (x + 0.12, y + 0.14)], color="accent", width=0.8, arrow="->")
    c.path([(x + 0.12, y - 0.14), (x - 0.12, y - 0.14)], color="accent", width=0.8, arrow="->")


def gap_icon(c, x, y):
    c.segment((x - 0.18, y + 0.16), (x + 0.18, y + 0.16), width=0.9)
    c.segment((x - 0.18, y - 0.16), (x + 0.18, y - 0.16), width=0.9)
    c.path([(x, y + 0.16), (x, y - 0.16)], color="accent", width=1.0, arrow="<->")


def cards_icon(c, x, y):
    c.rounded_rect(x - 0.2, y - 0.14, x + 0.04, y + 0.14, 0.03, color="muted", width=0.8, fill=tint("ink", 0.95))
    c.rounded_rect(x - 0.1, y - 0.14, x + 0.14, y + 0.14, 0.03, color="muted", width=0.8, fill=tint("ink", 0.9))
    c.rounded_rect(x, y - 0.14, x + 0.24, y + 0.14, 0.03, width=0.9)


def tail_icon(c, x, y):
    for k, h in enumerate((0.12, 0.2, 0.3)):
        bx = x - 0.22 + k * 0.22
        shade = k == 2
        c.rounded_rect(bx - 0.08, y - 0.16, bx + 0.08, y - 0.16 + h, 0.02,
                       color="accent" if shade else "ink", width=0.9,
                       fill=tint("accent", 0.55) if shade else None)


def settle_icon(c, x, y):
    c.segment((x - 0.22, y), (x + 0.22, y), color="muted", width=0.8, dash="dotted")
    for dx, dy in [(-0.18, 0.12), (-0.06, -0.1), (0.06, 0.05), (0.18, -0.02)]:
        c.point((x + dx, y + dy), r=1.0, color="accent")


STOPS = [
    (1.0, swap_icon, "1", ["The labels", "are arbitrary"]),
    (3.0, gap_icon, "2", ["Choose a", "statistic"]),
    (5.0, cards_icon, "3", ["Build the null", "by shuffling"]),
    (7.0, tail_icon, "4", ["Read the", "p value"]),
    (9.0, settle_icon, "5", ["How many", "shuffles"]),
]


@figure("f4-09-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, the labels are"
            " arbitrary, an open circle and a filled circle with arrows swapping them. Two, choose a statistic, two"
            " level lines with an up-and-down arrow for the gap between them. Three, build the null by shuffling, a"
            " small deck of cards. Four, read the p value, three bars with the tallest on the right shaded. Five, how"
            " many shuffles, scattered dots settling onto a dotted level. The chapter moves from the idea under the"
            " null to the statistic, the null distribution, the p value, and the number of shuffles to run.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
