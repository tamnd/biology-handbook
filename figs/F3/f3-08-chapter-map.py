"""F3, Chapter 8, fig:chapter-map. The seven stops of the chapter, left to right."""

from _f3_08 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A path with seven stops, left to right. One group for another, a carbon with a group swapped. The leaving"
       " group, a group departing with a pair of dots. Substitution in one step, a single arrow in and a single arrow"
       " out together. Inversion of the carbon, three bonds flipping like an umbrella. Substitution in two steps, a"
       " flat positive carbon between two arrows. What controls the path, a small signpost with four labels. The"
       " methyl donor of the cell, a sulfur handing over a methyl group. The last stop is drawn a little larger.")

STOPS = [
    (1.0, "one group\nfor another"),
    (2.6, "the leaving\ngroup"),
    (4.2, "one step"),
    (5.8, "inversion"),
    (7.4, "two steps"),
    (9.0, "what controls\nthe path"),
    (10.8, "the methyl\ndonor: SAM"),
]


@figure("f3-08-chapter-map", size=(w(0.95), 2.3), aspect="auto", alt=ALT)
def chapter_map(c):
    y = 1.35
    c.segment((0.7, y), (11.1, y), color="light", width=1.0)
    for i, (x, text) in enumerate(STOPS):
        last = i == len(STOPS) - 1
        r = 0.2 if last else 0.14
        c.circle((x, y), r, color="accent" if last else "ink", width=1.0,
                 fill="white")
        size = "footnotesize" if last else "scriptsize"
        color = "accent" if last else "ink"
        for j, line in enumerate(text.split("\n")):
            c.text((x, y - 0.4 - 0.26 * j), line, pos="center", size=size, color=color)
        c.text((x, y + 0.34), str(i + 1), pos="center", size="scriptsize", color="mutedtext")
