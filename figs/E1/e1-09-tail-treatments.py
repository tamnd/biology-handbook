"""E1, Chapter 9, fig:e1-09-tail-treatments (01-long-tailed-widowbird.md). The four treatments of Andersson 1982 for a male
with a tail of 50 cm, to one scale."""

from _e1_09 import CODE, measure, sheet, w, widowbird, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4
K = 0.062
CASES = [("shortened", 14, 10, "14 cm"), ("cut and glued back", 49, 25, "49 cm"), ("not cut", 50, None, "50 cm"),
         ("lengthened", 75, 45, "75 cm")]


@figure("e1-09-tail-treatments", size=(w(1), 2.75), panels=PANELS, cols=2,
        alt="Four panels, each with a black bird seen from the side and its tail drawn to one scale. Shortened: the tail ends"
            " at 14 centimetres, with a mark. Cut and glued back: about 49 centimetres with a mark in the middle. Not cut:"
            " about 50 centimetres. Lengthened: about 75 centimetres with a mark where the extra piece begins.")
def treatments(*panels):
    for a, (name, length, glue, label) in zip(panels, CASES, strict=True):
        sheet(a, 6.4, 2.45)
        a.caption = name
        x, y = 5.05, 1.05
        widowbird(a, x, y, K, length, glue=glue)
        measure(a, (x - K * length, y - 0.42), (x, y - 0.42), tick=0.1)
        words(a, x - K * length / 2, y - 0.75, label)
