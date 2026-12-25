"""F4, Chapter 3, fig:chapter-map. The path of the chapter: from the unseen difference, through chance and how to

use it, to blocking and blind measurement.
"""

from _f4_03 import CODE, coin, eye, w  # noqa: F401
from bhb.figlib import figure, tint


def two_seedlings_q(c, x, y):
    for dx, h in ((-0.12, 0.22), (0.12, 0.14)):
        c.segment((x + dx, y - 0.16), (x + dx, y - 0.16 + h), width=0.9)
        c.circle((x + dx, y - 0.16 + h + 0.03), 0.05, width=0.8)
    c.text((x + 0.26, y + 0.12), "?", pos="center", size="scriptsize", color="mutedtext")


def coin_icon(c, x, y):
    coin(c, x, y, r=0.2, face="")


def number_list(c, x, y):
    for k in range(3):
        c.segment((x - 0.18, y + 0.14 - 0.14 * k), (x + 0.18, y + 0.14 - 0.14 * k), width=0.8)


def block_grid(c, x, y):
    for dx in (-0.12, 0.12):
        for dy in (-0.12, 0.12):
            c.rounded_rect(x + dx - 0.09, y + dy - 0.09, x + dx + 0.09, y + dy + 0.09, 0.02, width=0.8)


def eye_icon(c, x, y):
    eye(c, x, y, r=0.2, barred=True)


STOPS = [
    (1.0, two_seedlings_q, "1", ["The unseen", "difference"]),
    (3.0, coin_icon, "2", ["Let chance", "decide"]),
    (5.0, number_list, "3", ["How to", "randomise"]),
    (7.0, block_grid, "4", ["Grouping", "into blocks"]),
    (9.0, eye_icon, "5", ["Blind", "measurement"]),
]


@figure("f4-03-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, the unseen difference,"
            " two seedlings of slightly different height with a question mark. Two, let chance decide, a coin. Three,"
            " how to randomise, a short list of numbers. Four, grouping into blocks, a grid of four small boxes."
            " Five, blind measurement, an eye with a bar across it. The first stop shows the differences you cannot"
            " name, the next two bring in chance, and the last two add the tools that work with chance.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
