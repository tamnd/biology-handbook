"""F1, Chapter 10, fig:chapter-map. The path of the chapter: from the resting power of a person and the food that

feeds it, through the power for each kilogram and where it goes among the organs, to power across the range of life
and the wrong ideas to watch for.
"""

from _f1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def glow_person(c, x, y, s=0.16):
    c.circle((x, y), s * 1.5, width=0.5, color="muted")
    c.circle((x - s * 0.3, y + s * 0.5), s * 0.3, width=0.9)
    c.segment((x - s * 0.3, y + s * 0.2), (x - s * 0.3, y - s * 0.6), width=0.9)
    c.circle((x + s * 0.7, y + s * 0.1), s * 0.32, width=0.9)


def plate_flame(c, x, y, s=0.16):
    c.segment((x - s, y - s * 0.6), (x + s, y - s * 0.6), width=1.0)
    c.path([(x, y + s * 0.8), (x + s * 0.4, y - s * 0.3), (x - s * 0.4, y - s * 0.3), (x, y + s * 0.8)],
           width=0.9, closed=True)


def weight_sun(c, x, y, s=0.16):
    c.rounded_rect(x - s, y - s * 0.6, x - s * 0.1, y + s * 0.3, s * 0.12, width=0.9)
    c.circle((x + s * 0.6, y + s * 0.1), s * 0.4, width=0.9)
    for dx, dy in ((0.9, 0), (0.6, 0.6), (0.6, -0.6)):
        c.segment((x + s * (0.6 + 0.45 * dx), y + s * (0.1 + 0.45 * dy)),
                  (x + s * (0.6 + 0.75 * dx), y + s * (0.1 + 0.75 * dy)), width=0.7)


def body_organs(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.6, y - s * 0.8, x + s * 0.6, y + s * 0.6, s * 0.3, width=0.9)
    c.circle((x, y + s * 0.9), s * 0.35, width=0.9)
    c.point((x, y + s * 0.9), r=1.4)
    c.point((x + s * 0.15, y - s * 0.05), r=1.4)


def mouse_elephant(c, x, y, s=0.16):
    c.circle((x - s * 0.7, y - s * 0.3), s * 0.22, width=0.9)
    c.circle((x + s * 0.5, y - s * 0.1), s * 0.55, width=0.9)
    c.segment((x - s, y + s * 0.8), (x + s, y - s * 0.7), color="muted", width=1.0)


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, glow_person, "1", ["The hundred-", "watt animal"]),
    (3.3, plate_flame, "2", ["Food as", "fuel"]),
    (5.6, weight_sun, "3", ["Power per", "kilogram"]),
    (7.9, body_organs, "4", ["Where the", "power goes"]),
    (10.2, mouse_elephant, "5", ["Across", "scales"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-10-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, the hundred-watt"
            " animal, a glowing person. Two, food as fuel, a plate with a flame. Three, power per kilogram, a weight"
            " beside a small sun. Four, where the power goes, a body with two shaded organs. Five, power across"
            " scales, a small mouse and a larger elephant on a sloping line. Six, wrong ideas to watch for, a warning"
            " triangle. The first two fix the resting power, the next two divide it, and the last two carry it across"
            " life.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
