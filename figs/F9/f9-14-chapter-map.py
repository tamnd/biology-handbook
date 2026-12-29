"""F9, Chapter 14, fig:f9-14-chapter-map. The six stops of the chapter."""

from _f9_14 import CODE, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

STOPS = ["how near", "the date", "the silence", "many at once", "the names", "its own terms"]


def icon(c, k, x, y):
    if k == 0:
        c.segment((x - 0.6, y), (x + 0.75, y), color="muted", width=1.2, dash="dashed")
        c.circle((x - 0.75, y), 0.16, color="ink", width=0.8, fill="accent")
        c.circle((x + 0.8, y), 0.16, color="ink", width=1.0, fill="white")
    elif k == 1:
        rect(c, x - 0.9, y - 0.6, x + 0.9, y + 0.6)
        for j in range(3):
            c.segment((x - 0.7, y + 0.3 - 0.3 * j), (x + 0.05, y + 0.3 - 0.3 * j), color="muted", width=1.4)
        c.circle((x + 0.5, y + 0.2), 0.26, color="accent", width=1.6)
    elif k == 2:
        rect(c, x - 0.6, y - 0.75, x + 0.6, y + 0.75)
        rect(c, x - 0.42, y - 0.32, x + 0.42, y + 0.18, fill=tint("accent", 0.75), color="accent", width=0.8)
        for dy in (0.5, -0.55):
            c.segment((x - 0.42, y + dy), (x + 0.42, y + dy), color="muted", width=1.4)
    elif k == 3:
        for dy in (0.6, 0.0, -0.6):
            c.arrow((x - 0.9, y + dy), (x + 0.42, y + 0.18 * dy), color="ink", width=1.4)
        c.circle((x + 0.65, y), 0.17, color="ink", width=0.8, fill="accent")
    elif k == 4:
        rect(c, x - 0.6, y - 0.75, x + 0.6, y + 0.75)
        c.segment((x - 0.42, y + 0.5), (x + 0.42, y + 0.5), color="ink", width=2.2)
        for j in range(2):
            c.segment((x - 0.42, y + 0.15 - 0.27 * j), (x + 0.42, y + 0.15 - 0.27 * j), color="muted", width=1.4)
        c.segment((x - 0.42, y - 0.52), (x + 0.15, y - 0.52), color="accent", width=2.2)
    else:
        c.spline([(x - 1.0, y + 0.05), (x - 0.85, y + 0.42), (x - 0.2, y + 0.45), (x + 0.45, y + 0.12), (x + 0.75, y + 0.12),
                  (x + 0.98, y + 0.42), (x + 1.02, y + 0.12), (x + 0.8, y - 0.06), (x + 0.4, y - 0.22), (x - 0.3, y - 0.42),
                  (x - 0.85, y - 0.32)], closed=True, fill=tint("muted", 0.55), color="ink", width=1.2)
        c.circle((x - 0.68, y + 0.02), 0.05, color="ink", width=0.8, fill="ink")
        c.segment((x - 0.55, y + 0.52), (x - 0.6, y + 0.8), color="accent", width=1.6)


@figure("f9-14-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A path with six numbered stops. One, how near: two dots and a dashed line. Two, the date: a letter. "
            "Three, the silence: a page with a gap. Four, many at once: three arrows to one point. Five, the "
            "names: a page with a last line in colour. Six, its own terms: a whale.")
def chapter_map(c):
    c.view(0, 15.87, 0, 7.5)
    c.path([(0.4, 3.75), (15.5, 3.75)], color="muted", width=1.2, arrow="->")
    for k, title in enumerate(STOPS):
        x, up = 1.55 + 2.5 * k, k % 2 == 0
        c.circle((x, 3.75), 0.34, color="ink", width=1.2, fill="white")
        c.text((x, 3.75), str(k + 1), pos="center", size="footnotesize", color="ink")
        icon(c, k, x, 5.1 if up else 2.4)
        words(c, x, 6.5 if up else 0.95, [title], color="ink")
