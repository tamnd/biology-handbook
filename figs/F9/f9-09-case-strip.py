"""F9, Chapter 9: the case of Carrie Buck in six steps, 1924 to 1927 [@lombardo1985; @buckvbell1927]."""

from _f9_09 import CODE, arrow, w, words  # noqa: F401
from bhb.figlib import figure

STEPS = [
    ("January 1924", ("a hearing sends her", "to the Colony")),
    ("September 1924", ("the board orders", "the operation")),
    ("November 1924", ("county court:", "no witness for her")),
    ("November 1925", ("highest court of", "Virginia: allowed")),
    ("2 May 1927", ("Supreme Court:", "eight to one")),
    ("19 October 1927", ("John Bell", "operates on her")),
]


@figure("f9-09-case-strip", size=(w(1), 2.6), aspect="equal",
        alt="Six numbered boxes in two rows, joined by arrows. 1, January 1924: a hearing sends her to the Colony. 2, "
            "September 1924: the board orders the operation. 3, November 1924, county court: no witness for her. 4, "
            "November 1925: the highest court of Virginia allows it. 5, 2 May 1927: the Supreme Court, eight to one. "
            "6, 19 October 1927: John Bell operates on her.")
def strip(c):
    wd, ht, gx, gy = 3.25, 1.75, 0.45, 0.55
    for i, (date, lines) in enumerate(STEPS):
        col, row = i % 3, i // 3
        x0, y0 = col * (wd + gx), -row * (ht + gy)
        last = i == len(STEPS) - 1
        c.rounded_rect(x0, y0, x0 + wd, y0 + ht, 0.1, color="accent" if last else "muted", fill="white", width=1.0)
        c.text((x0 + 0.15, y0 + ht - 0.35), "\\strut " + str(i + 1), pos="right", size="footnotesize", color="accent",
               math=False)
        c.text((x0 + 0.5, y0 + ht - 0.35), "\\strut " + date, pos="right", size="footnotesize", color="mutedtext",
               math=False)
        words(c, x0 + wd / 2, y0 + 0.62, lines)
        if col < 2:
            arrow(c, (x0 + wd + 0.05, y0 + ht / 2), (x0 + wd + gx - 0.05, y0 + ht / 2), color="ink")
    y = -gy / 2
    x3, x1 = 2 * (wd + gx) + wd / 2, wd / 2
    c.path([(x3, -0.04), (x3, y), (x1, y)], color="ink", width=1.0)
    arrow(c, (x1, y), (x1, -gy + 0.03), color="ink")
