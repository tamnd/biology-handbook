"""F1, Chapter 5, fig:chapter-map. The path of the chapter: build the counting bridge, read a concentration as a
count over a volume, learn the cell volumes, join them to go from molar to copies, meet the chance in a small count,
place it across scales, and clear up the wrong ideas.
"""

from _f1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def bridge(c, x, y, s=0.2):
    for k in range(3):
        yy = y - s + k * s
        c.segment((x - s * 1.4, yy), (x + s * 1.4, yy), width=0.9)
    c.segment((x - s * 0.7, y - s), (x - s * 0.7, y + s), width=0.6)
    c.segment((x + s * 0.7, y - s), (x + s * 0.7, y + s), width=0.6)


def box_over_v(c, x, y, s=0.2):
    c.rounded_rect(x - s * 1.2, y - s * 0.1, x + s * 1.2, y + s, 0.04, width=0.9)
    for dx, dy in [(-0.09, 0.06), (0.08, 0.1), (0.0, -0.02), (0.1, -0.04)]:
        c.point((x + dx, y + s * 0.45 + dy), r=1.0)
    c.segment((x - s * 1.2, y - s * 0.35), (x + s * 1.2, y - s * 0.35), width=0.8)
    c.text((x, y - s * 0.95), "V", size="footnotesize")


def three_cells(c, x, y, s=0.2):
    c.circle((x - s * 1.2, y - s * 0.2), 0.05, width=0.8)
    c.circle((x, y), 0.11, width=0.9)
    c.circle((x + s * 1.3, y + s * 0.1), 0.18, width=1.0)


def axis_map(c, x, y, s=0.2):
    c.segment((x - s * 1.2, y - s), (x - s * 1.2, y + s), width=1.0, arrow="->")
    c.segment((x + s * 1.2, y - s), (x + s * 1.2, y + s), width=1.0, arrow="->")
    for k in range(3):
        yy = y - s * 0.6 + k * s * 0.6
        c.segment((x - s * 1.2, yy), (x + s * 1.2, yy), width=0.5, dash="dotted")


def scatter_cells(c, x, y, s=0.2):
    spots = [(-1.3, 0.6, 1), (-0.4, 0.7, 0), (0.5, 0.6, 2), (1.3, 0.7, 0),
             (-1.3, -0.4, 0), (-0.4, -0.3, 1), (0.5, -0.4, 0), (1.3, -0.3, 1)]
    for gx, gy, n in spots:
        cx, cy = x + gx * s, y + gy * s
        c.rounded_rect(cx - s * 0.3, cy - s * 0.3, cx + s * 0.3, cy + s * 0.3, 0.02, width=0.5)
        for i in range(n):
            c.point((cx - s * 0.1 + i * s * 0.2, cy), r=0.7)


def ladder(c, x, y, s=0.18):
    c.segment((x - s * 0.7, y - s * 1.2), (x - s * 0.7, y + s * 1.2), width=0.9)
    c.segment((x + s * 0.7, y - s * 1.2), (x + s * 0.7, y + s * 1.2), width=0.9)
    for k in range(4):
        yy = y - s * 1.0 + k * s * 0.7
        c.segment((x - s * 0.7, yy), (x + s * 0.7, yy), width=0.7)


def warning(c, x, y, s=0.26):
    c.spline([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, bridge, "1", ["The counting", "bridge"]),
    (2.83, box_over_v, "2", ["Count over", "volume"]),
    (4.67, three_cells, "3", ["The volumes", "to know"]),
    (6.5, axis_map, "4", ["From molar", "to copies"]),
    (8.33, scatter_cells, "5", ["When chance", "rules"]),
    (10.17, ladder, "6", ["Across", "scales"]),
    (12.0, warning, "7", ["Wrong ideas", "to watch for"]),
]


@figure("f1-05-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with seven stops, left to right, each with a number and a small icon. One, the counting bridge,"
            " three rungs joining grams, moles and molecules. Two, concentration is a count over a volume, a box with"
            " dots divided by its size. Three, the volumes to know, three cells of growing size. Four, from molar to"
            " copies, a concentration axis mapped to a count. Five, when chance rules, scattered cells with some"
            " empty. Six, across scales, a ladder. Seven, wrong ideas to watch for, a warning triangle. The first"
            " three build the tools, the fourth joins them, the fifth meets the honesty of the number, and the last"
            " two place it and clear up mistakes.")
def chapter_map(c):
    c.path([(0.4, 0), (12.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
