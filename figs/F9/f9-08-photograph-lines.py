"""F9, Chapter 8, fig:f9-08-photograph-lines. A line drawing of the parts of the pattern of the wet form, made from the
printed description and from the mathematics of a helix. It is not traced from the photograph."""

import math

from _f9_08 import CODE, LINES, mark, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

CX, CY, U = 5.2, 5.15, 0.43


@figure("f9-08-photograph-lines", size=(w(1), 3.45), aspect="equal",
        alt="A line drawing of the pattern. Short dashes form a cross through the centre. A wide dark arc stands at the top"
            " and at the bottom. Level lines are numbered from the centre. The dashes lie on lines 1, 2, 3 and 5; line 4"
            " has an empty red ring.")
def photograph_lines(c):
    c.view(0, 15.87, 0, 10.35)
    rect(c, CX - 4.0, 0.2, CX + 4.0, 10.1, fill=tint("ink", 0.96), color="ink", width=1.1)
    for line in (0, 1, 2, 3, 4, 5, 10):
        for sy in (1, -1):
            y = CY + sy * line * U
            c.segment((CX - 3.75, y), (CX + 3.75, y), color="muted", width=0.45)
        c.text((CX - 4.15, CY + line * U), str(line), pos="left", size="footnotesize", color="ink")
    for line in LINES:
        for sx in (1, -1):
            for sy in (1, -1):
                x, y = CX + sx * mark(line) * U, CY + sy * line * U
                c.segment((x - 0.27, y), (x + 0.27, y), color="ink", width=3.2 if line < 4 else 2.4)
    for sy in (1, -1):
        c.path([(CX + 10 * U * math.cos(a), CY + sy * 10 * U * math.sin(a))
                for a in [math.radians(66 + 2 * k) for k in range(25)]], color="ink", width=7)
    c.circle((CX, CY), 0.16, color="ink", width=1.0, fill="white")
    x4 = 5.32 / (2 * math.pi * 10) * 34 * U
    for sx in (1, -1):
        c.circle((CX + sx * x4, CY + 4 * U), 0.2, color="accent", width=1.3, fill="white")
    notes = [(9.45, CX + 1.85, CY + 9.95 * U * 0.9, ["The arcs: a small step"], "ink"),
             (7.75, CX + 5.32 / 62.83 * 34 * U + 0.24, CY + 4 * U, ["The missing line 4"], "accent"),
             (6.35, CX + mark(3) * U + 0.32, CY + 3 * U, ["The cross: a helix"], "ink"),
             (5.0, CX + 0.2, CY, ["The centre of the film"], "ink")]
    for y, px, py, lines, col in notes:
        c.path([(9.75, y), (9.45, y), (px, py)], color="accent" if col == "accent" else "ink", width=0.8)
        for k, line in enumerate(lines):
            c.text((9.85, y - 0.5 * k), "\\strut " + line, pos="right", size="footnotesize", color="ink")
    words(c, 12.6, 2.2, ["Below the centre stand", "the same parts again."])
