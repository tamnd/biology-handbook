"""F6, Chapter 2, fig:f6-02-summary. A box, its name, its value, and three traps."""

from _f6_02 import CODE, cell, code, screen, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 3.1)
assert 17 // 20 == 0 and 0.1 + 0.2 != 0.3 and (200 + 100) % 256 == 44


@figure("f6-02-summary", size=SIZE, aspect="equal",
        alt="One large box in the middle with the name flipperMillimetres above it and the value 186 inside. Four notes"
            " point at it. To the name, what it is and in which unit. To the box, its type, int for a count and float64"
            " for a measure. To the value, can it be true. To the rim of the box, a largest value. Below, three small"
            " warnings side by side: 17 / 20 gives 0, 0.1 + 0.2 in two boxes gives 0.30000000000000004, and 200 + 100 gives 44 in a byte.")
def summary(c):
    sheet(c, *SIZE)
    x0, x1, y0, y1 = 1.75, 3.4, 1.45, 2.2
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill="white", color="ink", width=1.8)
    code(c, (x0 + x1) / 2, (y0 + y1) / 2, "186", size="Large")
    code(c, (x0 + x1) / 2, y1 + 0.2, "flipperMillimetres", size="normalsize")
    for y, lines, tip in ((2.68, ("a name: what it is,", "and in which unit"), (x0 - 0.03, y1 + 0.2)),
                          (1.72, ("a value:", "can it be true?"), (2.3, 1.78))):
        for i, t in enumerate(lines):
            words(c, 0.02, y - 0.17 * i, t, pos="right")
    c.arrow((1.42, 2.55), (1.84, y1 + 0.24), color="muted", width=0.9)
    c.arrow((1.1, 1.66), (2.28, 1.8), color="muted", width=0.9)
    for y, lines in ((2.68, ("a rim: the box", "has a largest value")), (1.86, ("a type: \\texttt{int} for", "a count, \\texttt{float64}", "for a measure"))):
        for i, t in enumerate(lines):
            words(c, 3.87, y - 0.17 * i, t, pos="right")
    c.arrow((3.83, 2.55), (x1 + 0.03, y1 + 0.02), color="muted", width=0.9)
    c.arrow((3.83, 1.72), (x1 + 0.03, 1.72), color="muted", width=0.9)
    for x, ask, out, note in ((0.03, "17 / 20", "0", "the rest is dropped"),
                              (1.78, "0.1 + 0.2", "0.30000000000000004", "in two boxes"),
                              (3.53, "200 + 100", "44", "too much for a \\texttt{byte}")):
        c.rounded_rect(x, 0.08, x + 1.6, 1.08, 0.06, fill=None, color="accent", width=1.0)
        code(c, x + 0.8, 0.92, ask)
        half = 0.68 if len(out) > 5 else 0.3
        screen(c, x + 0.8 - half, 0.48, 2 * half, [out], high=0.26)
        words(c, x + 0.8, 0.26, note)
