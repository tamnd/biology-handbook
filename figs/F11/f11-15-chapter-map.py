"""F11, Chapter 15, fig:chapter-map. The place of the chapter in the volume and its six stops."""

from _f11_15 import CODE, door, heads, mid, page, phone, range_mark, shield, two_bubbles, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("a doctor", "with a", "worry"), ("facts first,", "then the", "right door"),
         ("the price", "and the", "protection"), ("saying what", "you do", "not know"),
         ("trust is", "not a", "lecture"), ("a committee", "of five")]
STEP = 0.885


@figure("f11-15-chapter-map", size=(w(1), 3.05), aspect="equal",
        alt="At the top a bar of five parts of the volume; the last, acting, is marked, you are here. "
            "Below, six numbered stops with small drawings: a doctor with a worry; facts first, then the "
            "right door; the price and the protection; saying what you do not know; trust is not a "
            "lecture; a committee of five. Brackets: one voice, many ears, a decision.")
def chapter_map(c):
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.65), (x + width, 2.65), (x + width, 2.95), (x, 2.95)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 4 else "white")
        mid(c, x + width / 2, 2.8, name)
        x += width
    m = x - 0.41
    c.path([(m - 0.09, 2.51), (m, 2.61), (m + 0.09, 2.51)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, m, 2.4, "you are here")
    y = 1.86
    xs = [0.45 + STEP * k for k in range(6)]
    c.segment((xs[0], 1.46), (xs[5], 1.46), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.46), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.46, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.22 - 0.165 * i, line)
    phone(c, xs[0], y, 0.42)
    page(c, xs[1] - 0.17, y, 0.36)
    door(c, xs[1] + 0.17, y - 0.2, 0.4)
    shield(c, xs[2], y, 0.42)
    range_mark(c, xs[3], y)
    two_bubbles(c, xs[4], y - 0.04)
    heads(c, xs[5], y - 0.03)
    for a, b, name in ((0, 2, "one voice"), (3, 4, "many ears"), (5, 5, "a decision")):
        c.brace((xs[b] + 0.38, 0.72), (xs[a] - 0.38, 0.72), name, math=False)
