"""F11, Chapter 4, fig:summary. Four pillars carry one yes, and each has the question that tests it."""

from _f11_04 import CODE, box, mid, tint, w  # noqa: F401
from bhb.figlib import figure

PILLARS = [(("under-", "standing"), ("Say it", "back.")),
           (("freedom",), ("Who learns", "of a no?")),
           (("a mind that", "can decide"), ("About this,", "now?")),
           (("a way out",), ("Can the tube", "be found?"))]


@figure("f11-04-summary", size=(w(1), 3.1), aspect="equal",
        alt="Four pillars carry a roof with the word yes. Understanding: say it back. Freedom: who learns of a "
            "no? A mind that can decide: about this, now? A way out: can the tube be found? The floor under the "
            "pillars reads: a talk, and then a paper.")
def summary(c):
    box(c, 0.1, 0.02, 5.2, 0.32, fill=tint("ink", 0.8), width=1.2)
    mid(c, 2.65, 0.17, "a talk, and then a paper")
    for k, (name, test) in enumerate(PILLARS):
        x = 0.8 + 1.235 * k
        box(c, x - 0.52, 0.42, x + 0.52, 2.12, fill=tint("series1", 0.85), width=1.1)
        for y0 in (0.32, 2.12):
            box(c, x - 0.58, y0, x + 0.58, y0 + 0.1, fill="white", width=1.0)
        mid(c, x, 1.78, name)
        c.segment((x - 0.4, 1.45), (x + 0.4, 1.45), color="ink", width=0.7)
        mid(c, x, 0.98, test)
    c.path([(0.05, 2.22), (5.25, 2.22), (2.65, 3.02)], closed=True, color="ink", width=1.4, fill=tint("series1", 0.6))
    mid(c, 2.65, 2.5, "yes")
