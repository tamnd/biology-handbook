"""F11, Chapter 4, fig:thirteen-letters. (a) 2 of 13 positive letters are true. (b) v(p) for s = 0.9 and c = 0.95."""

from _f11_04 import CODE, box, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure

S, C = 0.9, 0.95


def v(p):
    return S * p / (S * p + (1 - C) * (1 - p))


def envelope(c, x, y, full):
    box(c, x - 0.18, y - 0.12, x + 0.18, y + 0.12, fill=tint("series4", 0.35) if full else "white", width=1.0)
    c.path([(x - 0.18, y + 0.12), (x, y - 0.02), (x + 0.18, y + 0.12)], color="ink", width=0.9)


@figure("f11-04-thirteen-letters", size=(w(1), 2.75), aspect="equal",
        alt="Panel a: thirteen envelopes in rows of five, five and three. Two are filled: have the illness. "
            "Eleven are empty: do not have it. Panel b: a curve that rises from zero, steeply at first and then "
            "flat. Across: people who are ill, 0 to 50 percent. Upwards: positive letters that are true, 0 to 100"
            " percent. Three points are marked: 1 percent gives 15, 10 percent gives 67, and 50 percent gives 95.")
def letters(c):
    words(c, 0.0, 2.6, "(a)")
    for k in range(13):
        envelope(c, 0.2 + 0.44 * (k % 5), 2.2 - 0.36 * (k // 5), k < 2)
    envelope(c, 0.2, 0.72, True)
    words(c, 0.44, 0.72, "2 have the illness")
    envelope(c, 0.2, 0.38, False)
    words(c, 0.44, 0.38, "11 do not have it")
    x0, y0, wide, high = 2.98, 0.52, 2.1, 1.8                  # inches for 0 to 50 percent and 0 to 100 percent

    def at(p, q):
        return x0 + wide * p / 0.5, y0 + high * q
    words(c, 2.5, 2.6, "(b)")
    words(c, 2.78, 2.6, "true among positive letters, \\%")
    for q in (0.25, 0.5, 0.75, 1.0):
        c.segment(at(0, q), at(0.5, q), color="light", width=0.6)
    c.segment((x0, y0), (x0 + wide + 0.12, y0), color="ink", width=1.0, arrow="->")
    c.segment((x0, y0), (x0, y0 + high + 0.12), color="ink", width=1.0, arrow="->")
    for q in (0, 50, 100):
        c.segment((x0 - 0.04, y0 + high * q / 100), (x0, y0 + high * q / 100), color="ink", width=0.8)
        words(c, x0 - 0.04, y0 + high * q / 100, str(q), pos="left")
    for p in (0, 10, 30, 50):
        x = x0 + wide * p / 50
        c.segment((x, y0 - 0.04), (x, y0), color="ink", width=0.8)
        mid(c, x, y0 - 0.14, str(p))
    mid(c, x0 + wide / 2, 0.14, "people who are ill, \\%")
    c.path([at(0.5 * (k / 160) ** 2, v(0.5 * (k / 160) ** 2)) for k in range(161)], color="series4", width=1.8)
    for p, name, dx, dy in ((0.01, "15", 0.09, -0.02), (0.1, "67", 0.08, -0.12), (0.5, "95", -0.05, -0.17)):
        q = at(p, v(p))
        c.circle(q, 0.04, color="ink", width=0.9, fill="white")
        words(c, q[0] + dx, q[1] + dy, name, pos="right" if dx > 0 else "center")
