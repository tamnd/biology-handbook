"""F3, Chapter 14, fig:chapter-map. Eight stops in two groups: the two-electron world, then the one-electron world."""

from _f3_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A path with eight stops, left to right. Counting the oxidation level, oxidation and reduction, the redox"
       " steps of life, and the hydride currency are drawn in one colour for the two-electron world. The unpaired"
       " electron, the radical chain, oxygen and reactive species, and the antioxidant are drawn in another colour"
       " for the one-electron world.")


@figure("f3-14-chapter-map", size=(w(0.95), 2.6), aspect="auto", alt=ALT)
def chapter_map(c):
    stops = [
        ("count the\noxidation level", "accent"),
        ("oxidation and\nreduction", "accent"),
        ("the redox\nsteps of life", "accent"),
        ("the hydride\ncurrency", "accent"),
        ("the unpaired\nelectron", "ink"),
        ("the radical\nchain", "ink"),
        ("oxygen and\nreactive species", "ink"),
        ("the\nantioxidant", "ink"),
    ]
    n = len(stops)
    x0, dx = 0.7, 0.72
    y = 1.6
    for i, (text, col) in enumerate(stops):
        x = x0 + i * dx
        c.circle((x, y), 0.12, color=col, width=0.9, fill="white")
        c.point((x, y), color=col, r=1.4)
        if i < n - 1:
            c.segment((x + 0.14, y), (x0 + (i + 1) * dx - 0.14, y), color="muted", width=0.7)
        yt = y + 0.42 if i % 2 == 0 else y - 0.42
        for k, line in enumerate(text.split("\n")):
            c.text((x, yt + (0.16 if i % 2 == 0 else -0.16) - k * 0.2 + (0.1 if i % 2 == 0 else 0.0)),
                   line, pos="center", size="scriptsize", color=col)
    c.text((x0 + 1.5 * dx, 0.35), "the two-electron world", pos="center", size="scriptsize", color="accent")
    c.text((x0 + 5.5 * dx, 0.35), "the one-electron world", pos="center", size="scriptsize", color="ink")
