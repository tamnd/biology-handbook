"""F4, Chapter 2, fig:chapter-map. The path of the chapter: from what would have happened anyway, through the three

kinds of control, to Lind's trial of 1747.
"""

from _f4_02 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def two_lines(c, x, y):
    c.path([(x - 0.2, y - 0.16), (x + 0.2, y + 0.16)], width=0.9)
    c.path([(x - 0.2, y - 0.16), (x + 0.2, y - 0.02)], width=0.9)
    c.segment((x + 0.2, y - 0.02), (x + 0.2, y + 0.16), color="accent", width=1.0)


def two_trays(c, x, y):
    for dx in (-0.16, 0.16):
        c.rounded_rect(x + dx - 0.1, y - 0.16, x + dx + 0.1, y + 0.08, 0.03, width=0.8)
    c.circle((x, y + 0.28), 0.07, width=0.8)


def two_pills(c, x, y):
    c.circle((x - 0.14, y), 0.1, width=0.9)
    c.circle((x + 0.14, y), 0.1, width=0.9)
    c.segment((x + 0.08, y - 0.06), (x + 0.2, y + 0.06), color="accent", width=1.0)


def dish(c, x, y):
    c.circle((x, y), 0.2, width=0.9)
    c.arc((x, y), 0.1, 200, 340, width=1.0, color="accent")


def cups_row(c, x, y):
    for k in range(3):
        xx = x - 0.2 + k * 0.2
        c.path([(xx - 0.05, y + 0.12), (xx + 0.05, y + 0.12), (xx + 0.03, y - 0.1), (xx - 0.03, y - 0.1)],
               width=0.8, closed=True, color="mutedtext" if k < 2 else "ink")


STOPS = [
    (1.0, two_lines, "1", ["What happens", "anyway"]),
    (3.0, two_trays, "2", ["The untreated", "control"]),
    (5.0, two_pills, "3", ["The blank", "and the sham"]),
    (7.0, dish, "4", ["The known", "positive"]),
    (9.0, cups_row, "5", ["Lind and", "the trial"]),
]


@figure("f4-02-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with five stops, left to right, each with a number and a small icon. One, what would have"
            " happened anyway, two lines rising from one start with a gap marked between their ends. Two, the"
            " untreated control, two trays side by side under one sun. Three, the blank and the sham, two identical"
            " pills with one marked empty. Four, the known positive, a dish with a clear zone where a known cure"
            " works. Five, Lind and the scurvy trial, six cups in a row with the fruit cup framed. The first stop"
            " builds the control, the next three add its three kinds, and the last reads them in a real trial.")
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
