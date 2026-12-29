"""F6, Chapter 2, fig:f6-02-letters. The bytes of the name Adélie in UTF-8, worked out by the program."""

from _f6_02 import CODE, NEW, code, sheet, w, words  # noqa: F401
from bhb.figlib import figure

NAME = "Adélie"
BYTES = [list(ch.encode("utf8")) for ch in NAME]
assert sum(map(len, BYTES)) == 7 and BYTES[2] == [195, 169]
SIZE = (w(0.92), 1.75)


@figure("f6-02-letters", size=SIZE, aspect="equal",
        alt="The six letters of the name Adélie in a row, A, d, é, l, i, e. Under each letter stands a small box with"
            " its number in the memory, 65, 100, 108, 105 and 101. Under the é stand two boxes, 195 and 169, on a tint."
            " A bracket above says 6 letters and a bracket below says len gives 7.")
def letters(c):
    sheet(c, *SIZE)
    wide, gap, x = 0.5, 0.12, 0.23
    first, k = x, 0
    for ch, bs in zip(NAME, BYTES, strict=True):
        span = wide * len(bs)
        c.text((x + span / 2, 1.16), "\\strut " + ch, size="large", gap=0)
        c.segment((x + span / 2, 1.03), (x + span / 2, 0.92), color="muted", width=0.8)
        for b in bs:
            c.polygon([(x, 0.56), (x + wide, 0.56), (x + wide, 0.88), (x, 0.88)], width=1.0,
                      fill=NEW if len(bs) > 1 else "white")
            code(c, x + wide / 2, 0.72, str(b))
            x += wide
            k += 1
        x += gap
    last = x - gap
    c.path([(first, 1.32), (first, 1.38), (last, 1.38), (last, 1.32)], width=0.9)
    words(c, (first + last) / 2, 1.51, "6 letters")
    c.path([(first, 0.46), (first, 0.4), (last, 0.4), (last, 0.46)], width=0.9)
    words(c, (first + last) / 2, 0.24, "\\texttt{len} gives 7")
