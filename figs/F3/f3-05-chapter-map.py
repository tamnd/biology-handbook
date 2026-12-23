"""F3, Chapter 5, fig:chapter-map. The six sections of the chapter, in reading order, from a smell you can tell apart
to the many medicines that come in two hands."""

from _f3_05 import w  # noqa: F401
from bhb.figlib import figure

STOPS = [
    ("1", "A smell in\nthe mirror", "above"),
    ("2", "The\nstereocentre", "below"),
    ("3", "The two\nmirror forms", "above"),
    ("4", "Naming the\ntwo forms", "below"),
    ("5", "Why life tells\nleft from right", "above"),
    ("6", "More than\none centre", "below"),
]


@figure("f3-05-chapter-map", size=(w(0.95), 2.3),
        alt="A path with six numbered stops, left to right. One, a smell in the mirror. Two, the stereocentre. Three,"
            " the two mirror forms. Four, naming the two forms. Five, why life tells left from right. Six, more than"
            " one centre. The captions sit above and below the path in turn.")
def chapter_map(c):
    x0, x1 = 0.0, 10.0
    y = 0.0
    c.segment((x0 - 0.3, y), (x1 + 0.3, y), color="muted", width=1.2)
    for i, (num, label, side) in enumerate(STOPS):
        x = x0 + i * (x1 - x0) / (len(STOPS) - 1)
        c.circle((x, y), 0.28, fill="light", color="ink", width=1.1)
        c.text((x, y), num, pos="center")
        lines = label.split("\n")
        base = 0.95 if side == "above" else -0.6
        for k, line in enumerate(lines):
            yy = base - 0.34 * k if side == "above" else base - 0.34 * k
            c.text((x, yy), line, pos="center", size="footnotesize")
