"""F11, Chapter 11, fig:summary. Three accidents: what happened, what was found, what came of it."""

from _f11_11 import CODE, box, mid, tint, w  # noqa: F401
from bhb.figlib import figure

ROWS = [
    (("Birmingham", "1978"), ("from the laboratory,", "path unknown"), ("a duty to report", "the virus")),
    (("Pirbright", "2007"), ("shared drains,", "nobody in charge"), ("a second office", "checks")),
    (("Atlanta", "2014"), ("a step", "left out"), ("an open", "review")),
]
COLS = [(0.02, 1.32), (1.75, 3.3), (3.73, 5.26)]


@figure("f11-11-summary", size=(w(1), 2.6), aspect="equal",
        alt="Three rows with arrows from left to right: what happened, what was found, what came of it. Birmingham "
            "1978: from the laboratory, path unknown; a duty to report the virus. Pirbright 2007: shared drains, "
            "nobody in charge; a second office checks. Atlanta 2014: a step left out; an open review.")
def summary(c):
    for (x0, x1), head in zip(COLS, ("what happened", "what was found", "what came of it"), strict=True):
        mid(c, (x0 + x1) / 2, 2.42, head)
    for k, row in enumerate(ROWS):
        y = 1.95 - 0.76 * k
        for i, ((x0, x1), lines) in enumerate(zip(COLS, row, strict=True)):
            box(c, x0, y - 0.29, x1, y + 0.29, width=1.8 if i == 0 else 1.0,
                fill=("white", tint("muted", 0.8), tint("series4", 0.65))[i])
            mid(c, (x0 + x1) / 2, y, lines)
        for i in (0, 1):
            c.segment((COLS[i][1] + 0.05, y), (COLS[i + 1][0] - 0.05, y), color="ink", width=1.4, arrow="->")
