"""E1, Chapter 1, fig:e1-01-chapter-map. The seven stops of the chapter: a living thing and what we do with it. Our own
drawing."""

from _e1_01 import CODE, hare, ladybird, leaf, moth, w, words  # noqa: F401
from bhb.figlib import figure, tint

STOPS = [("ladybirds", "watch"), ("a hare", "one life"), ("moths", "count"), ("a test", "define"),
         ("mustard", "compare"), ("leaves", "measure"), ("paper moths", "model")]


@figure("e1-01-chapter-map", size=(w(1), 1.9),
        alt="A path from left to right with seven stops. The stops are ladybirds, watch; a hare, one life; moths, count;"
            " a test, define; mustard, compare; leaves, measure; and paper moths, model. A small drawing stands above"
            " each stop.")
def chapter_map(c):
    d = 1.55
    c.arrow((-0.6, 0), (6 * d + 0.75, 0), color="muted", width=1.2)
    for k, (a, b) in enumerate(STOPS):
        c.circle((k * d, 0), 0.09, color="ink", width=0.8, fill="accent")
        words(c, (k * d, -0.42), a, size="footnotesize")
        words(c, (k * d, -0.84), b, size="footnotesize", color="mutedtext")
    y = 0.95
    ladybird(c, -0.4, y - 0.05, r=0.27, black=True)
    ladybird(c, 0.32, y - 0.05, r=0.27)
    hare(c, d + 0.02, y - 0.1, s=0.48, brown=True)
    moth(c, 2 * d, y, s=0.55, fill=tint("ink", 0.62), spots=3)
    for j, ok in enumerate((True, False, True)):
        q = y + 0.42 - 0.42 * j
        c.polygon([(3 * d - 0.42, q - 0.13), (3 * d - 0.16, q - 0.13), (3 * d - 0.16, q + 0.13),
                   (3 * d - 0.42, q + 0.13)], fill="accent" if ok else "white", color="ink", width=0.8)
        c.segment((3 * d - 0.02, q), (3 * d + 0.5, q), color="ink", width=1.2)
    x = 4 * d
    c.segment((x, y - 0.6), (x, y + 0.35), color="ink", width=1.0)
    for a, b in ((-0.16, 0.38), (0.16, 0.38), (0.0, 0.55)):
        for u, v in ((-0.07, -0.07), (0.07, -0.07), (-0.07, 0.07), (0.07, 0.07)):
            c.circle((x + a + u, y + b + v), 0.065, color="ink", width=0.5, fill=tint("accent", 0.5))
    for s, q in ((-1, y - 0.3), (1, y - 0.12)):
        c.spline([(x, q), (x + s * 0.22, q + 0.14), (x + s * 0.46, q + 0.12), (x + s * 0.24, q)], color="ink",
                 width=0.7, closed=True, fill=tint("ink", 0.8))
    for u, h in ((-0.42, 0.8), (0.0, 1.15), (0.4, 0.95)):
        leaf(c, 5 * d + u, y - 0.6, h=h)
    moth(c, 6 * d - 0.36, y + 0.15, s=0.36, fill="white")
    moth(c, 6 * d + 0.36, y - 0.1, s=0.36, fill=tint("ink", 0.35))
