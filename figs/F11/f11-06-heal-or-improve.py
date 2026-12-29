"""F11, Chapter 6, fig:heal-or-improve. A bar from healing to improving with a middle where people disagree, and five
cards that hang from it."""

from _f11_06 import CODE, box, drop, mid, w  # noqa: F401
from bhb.figlib import figure, tint

CARDS = [(0.53, 0.53, ("ends the", "pain of a", "blood disease")),
         (1.587, 2.05, ("protects", "a healthy", "person from", "an infection")),
         (2.645, 2.645, ("lowers a", "high risk", "of a heart", "attack")),
         (3.703, 3.24, ("slows the loss", "of muscle", "in old age")),
         (4.76, 4.76, ("makes a", "healthy", "runner faster"))]
TOP = 1.95


def shield(c, x, y):
    c.path([(x - 0.13, y + 0.14), (x, y + 0.18), (x + 0.13, y + 0.14), (x + 0.12, y - 0.02), (x, y - 0.17),
            (x - 0.12, y - 0.02)], closed=True, color="ink", width=1.0, fill=tint("series1", 0.6))


def heart(c, x, y):
    c.spline([(x, y + 0.09), (x + 0.08, y + 0.16), (x + 0.16, y + 0.08), (x + 0.1, y - 0.06), (x, y - 0.16),
              (x - 0.1, y - 0.06), (x - 0.16, y + 0.08), (x - 0.08, y + 0.16)], closed=True, color="ink", width=1.0,
             fill=tint("series1", 0.6))


def stick(c, x, y, pts, head):
    for line in pts:
        c.path([(x + a, y + b) for a, b in line], color="ink", width=1.5)
    c.circle((x + head[0], y + head[1]), 0.045, color="ink", width=1.0, fill=tint("series1", 0.6))


@figure("f11-06-heal-or-improve", size=(w(1), 3.1), aspect="equal",
        alt="A long bar with the words to heal at the left end and to improve at the right end. The middle "
            "third is hatched and reads: people disagree here. Under the bar hang five cards. At the left: ends "
            "the pain of a blood disease. In the middle: protects a healthy person from an infection; lowers a "
            "high risk of a heart attack; slows the loss of muscle in old age. At the right: makes a healthy "
            "runner faster.")
def heal_or_improve(c):
    x0, x1, a, b, y0, y1 = 0.02, 5.27, 1.77, 3.52, 2.45, 2.7
    box(c, x0, y0, x1, y1, fill="white", width=1.0)
    box(c, x0, y0, a, y1, fill=tint("ink", 0.88), width=0.8)
    box(c, b, y0, x1, y1, fill=tint("ink", 0.7), width=0.8)
    n = 14
    d = (b - a) / n
    for k in range(n):
        c.segment((a + k * d, y0), (a + (k + 1) * d, y1), color="muted", width=0.8)
    box(c, x0, y0, x1, y1, width=1.4)
    mid(c, (x0 + a) / 2, 2.9, "to heal")
    mid(c, (a + b) / 2, 2.9, "people disagree here")
    mid(c, (b + x1) / 2, 2.9, "to improve")
    for x, m, lines in CARDS:
        c.segment((m, y0), (x, TOP), color="ink", width=1.0)
        c.rounded_rect(x - 0.505, 0.55, x + 0.505, TOP, 0.05, color="ink", width=1.0, fill="white")
        c.circle((x, TOP - 0.07), 0.025, color="ink", width=0.8, fill="white")
        for i, line in enumerate(lines):
            mid(c, x, 1.28 - 0.165 * i, line)
    y = 1.63
    drop(c, 0.53, y, 1.1)
    shield(c, 1.587, y)
    heart(c, 2.645, y)
    stick(c, 3.703, y, [[(-0.08, -0.18), (-0.04, -0.03), (0.02, 0.08)], [(-0.04, -0.03), (0.02, -0.18)],
                        [(0.0, 0.04), (0.12, 0.0)], [(0.12, 0.02), (0.12, -0.18)]], (0.05, 0.13))
    stick(c, 4.76, y, [[(-0.18, -0.12), (-0.08, -0.08), (0.0, -0.04), (0.04, 0.08)], [(0.0, -0.04), (0.11, -0.05),
                       (0.08, -0.17)], [(0.03, 0.06), (-0.09, 0.05), (-0.13, -0.02)], [(0.03, 0.06), (0.1, 0.0), (0.17, 0.05)]],
          (0.08, 0.14))
