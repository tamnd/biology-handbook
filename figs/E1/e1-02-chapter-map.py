"""E1, Chapter 2, fig:e1-02-chapter-map. The seven stops of the chapter. Not to scale."""

from _e1_02 import CODE, rock_pigeon, w, words  # noqa: F401
from bhb.figlib import figure, tint


def book(c, x, y):
    c.polygon([(x, y - 0.3), (x - 0.62, y - 0.2), (x - 0.62, y + 0.42), (x, y + 0.32)], fill="white", width=1.0)
    c.polygon([(x, y - 0.3), (x + 0.62, y - 0.2), (x + 0.62, y + 0.42), (x, y + 0.32)], fill="white", width=1.0)
    for k in range(3):
        c.segment((x - 0.5, y + 0.24 - 0.15 * k), (x - 0.12, y + 0.17 - 0.15 * k), color="muted", width=0.8)
        c.segment((x + 0.12, y + 0.17 - 0.15 * k), (x + 0.5, y + 0.24 - 0.15 * k), color="muted", width=0.8)


def bird(c, x, y):
    rock_pigeon(c, x + 0.15, y - 0.05, 0.52, fill=tint("ink", 0.72))


def rising(c, x, y):
    c.segment((x - 0.6, y - 0.4), (x + 0.65, y - 0.4), color="muted", width=0.9)
    c.segment((x - 0.6, y - 0.4), (x - 0.6, y + 0.55), color="muted", width=0.9)
    c.path([(x - 0.6 + 1.15 * k / 20, y - 0.35 + 0.85 * (2 ** (5 * k / 20) - 1) / 31) for k in range(21)],
           color="accent", width=1.5)


def three_boxes(c, x, y):
    for k in (-1, 0, 1):
        yy = y + 0.05 + 0.33 * k
        c.polygon([(x - 0.62, yy - 0.1), (x - 0.3, yy - 0.1), (x - 0.3, yy + 0.1), (x - 0.62, yy + 0.1)],
                  fill="white", width=1.0)
        c.segment((x - 0.27, yy), (x + 0.2, y + 0.05 + 0.08 * k), color="muted", width=0.9)
    c.polygon([(x + 0.22, y - 0.14), (x + 0.62, y - 0.14), (x + 0.62, y + 0.24), (x + 0.22, y + 0.24)],
              fill="accent", width=1.0)


def no_target(c, x, y):
    for r in (0.48, 0.3, 0.12):
        c.circle((x, y + 0.05), r, color="muted", width=1.0, fill="white")
    c.segment((x - 0.52, y - 0.47), (x + 0.52, y + 0.57), color="accent", width=1.6)


def two_sheets(c, x, y):
    for sx in (-0.38, 0.38):
        c.polygon([(x + sx - 0.28, y - 0.36), (x + sx + 0.28, y - 0.36), (x + sx + 0.28, y + 0.44),
                   (x + sx - 0.28, y + 0.44)], fill="white", width=1.0)
        for k in range(4):
            c.segment((x + sx - 0.18, y + 0.28 - 0.17 * k), (x + sx + 0.18, y + 0.28 - 0.17 * k), color="muted",
                      width=0.8)


def dots(c, x, y):
    for dx, dy, f in ((-0.5, 0.0, "muted"), (-0.18, 0.0, "muted"), (0.24, 0.0, "ink"), (0.56, 0.0, "white")):
        c.circle((x + dx, y + dy + 0.03), 0.14, color="ink", width=0.9, fill=f)


STOPS = [(book, ["Older ideas"]), (bird, ["The breeder"]), (rising, ["Too many born"]), (three_boxes, ["The argument"]),
         (no_target, ["No aim"]), (two_sheets, ["Two men"]), (dots, ["The gap"])]


@figure("e1-02-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with seven numbered stops from left to right, each with a small icon and a title. Older ideas: an old"
            " book. The breeder: a pigeon. Too many born: a curve that rises ever faster. The argument: three boxes that"
            " join into one. No aim: a target crossed out. Two men: two sheets of paper side by side. The gap: two grey"
            " dots and a black and a white dot.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(STOPS):
        x = 1.4 + 2.1 * k
        up = k % 2 == 0
        c.circle((x, 3.75), 0.34, color="accent" if k == 3 else "ink", width=1.1, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, x, 5.1 if up else 2.35)
        words(c, x, 6.5 if up else 0.95, title, 0.5)
