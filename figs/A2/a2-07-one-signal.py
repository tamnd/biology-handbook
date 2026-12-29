"""A2, Chapter 7, fig:a2-07-one-signal (01-one-kind-of-signal-for-all.md). Three weights on a muscle and the impulses of one fibre. The times are made up: the rate starts high and falls to a steady value, after Adrian and Zotterman 1926."""

from _a2_07 import GREY, NERVE, SHADE, line, muscle, say, strokes, train, w
from bhb.figlib import figure

W, H = w(1), 3.12
PANELS = 5           # the numbers 1 to 5 in the first row are the five steps
X0, X1 = 2.02, 4.82
ROWS = [("small weight", 5, 0.12), ("middle weight", 10, 0.18), ("large weight", 20, 0.26)]


@figure("a2-07-one-signal", size=(W, H), aspect="equal",
        alt="Three rows, one below the other. In each row a muscle hangs from a hook with a weight below it, and a line at the right shows impulses as upright "
            "strokes over two seconds. Small weight: 5 strokes. Middle weight: 10 strokes. Large weight: 20 strokes. All strokes have the same height, and in "
            "each row they stand closer at the start than at the end.")
def one_signal(c):
    c.view(0, W, 0, H)
    for k, (name, n, size) in enumerate(ROWS):
        y = H - 0.16 - 0.90 * k
        x = 0.36
        long = 0.36 + 0.03 * k
        c.segment((x - 0.22, y), (x + 0.22, y), color="ink", width=2.2)
        c.segment((x, y), (x, y - 0.06), color="ink", width=1.2)
        muscle(c, x, y - 0.06, long, 0.19 - 0.012 * k)
        q = y - 0.06 - long
        c.segment((x, q), (x, q - 0.06), color="ink", width=1.0)
        c.rounded_rect(x - size / 2 - 0.02, q - 0.06 - size * 0.8, x + size / 2 + 0.02, q - 0.06, 0.02, fill=GREY, color="ink", width=0.8)
        base = y - 0.50
        line(c, (x + 0.07, y - 0.24), (0.62, y - 0.20), (0.72, y - 0.16), (0.82, y - 0.15), color=NERVE, width=1.8)
        say(c, 0.66, y - 0.42, name, pos="right")
        c.segment((X0, base), (X1, base), color="ink", width=0.7)
        strokes(c, train(X0, X1, n), base, 0.36, width=1.6)
    y = 0.28
    c.segment((X0, y), (X1, y), color="ink", width=0.9)
    for x, t in ((X0, "0"), ((X0 + X1) / 2, "1"), (X1, "2")):
        c.segment((x, y - 0.03), (x, y + 0.03), color="ink", width=0.9)
        say(c, x, 0.12, t)
    say(c, X0 - 0.12, 0.12, "seconds", pos="left")
    y = H - 0.16
    c.arrow((X1, y - 0.50), (5.12, y - 0.50), color=NERVE, width=1.8)
    for n, (a, b) in enumerate(((0.62, y - 0.60), (0.12, y - 0.26), (1.00, y - 0.15), ((X0 + X1) / 2 + 0.05, y - 0.02), (5.12, y - 0.32)), 1):
        c.circle((a, b), 0.105, fill=SHADE, color="ink")
        c.text((a, b), str(n))
