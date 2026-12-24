"""F1, Chapter 11, fig:chapter-map. The six stops of the chapter, left to right: the ten to one story, counting your

own cells, the red cell majority, counting the passengers, the ratio is about one, and the wrong ideas.
"""

from _f1_11 import CODE, w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    ("1", "the ten to", "one story"),
    ("2", "counting", "your cells"),
    ("3", "the red cell", "majority"),
    ("4", "counting the", "passengers"),
    ("5", "the ratio is", "about one"),
    ("6", "wrong", "ideas"),
]


@figure("f1-11-chapter-map", size=(w(0.9), 1.9), aspect="auto",
        alt="A path with six numbered stops, left to right. One, the ten to one story. Two, counting your own cells."
            " Three, the red cell majority. Four, counting the passengers. Five, the ratio is about one. Six, wrong"
            " ideas to watch for. The first stop sets the question, the next three build the two counts, and the"
            " fifth draws the answer.")
def chapter_map(c):
    y = 20
    xs = [10, 28, 46, 64, 82, 100]
    c.segment((xs[0], y), (xs[-1], y), color="muted", width=1.0)
    for x, (num, l1, l2) in zip(xs, STOPS):
        c.circle((x, y), 3.4, color="ink", width=1.1, fill="white")
        c.text((x, y), num, pos="center", size="footnotesize")
        c.text((x, y - 5), l1, pos="below", size="footnotesize")
        c.text((x, y - 8.2), l2, pos="below", size="footnotesize")
