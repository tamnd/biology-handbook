"""F7, Chapter 1, fig:f7-01-losses. The same loss in both samples, and a loss that differs."""

from _f7_01 import CODE, frame, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

EVEN = (0.8, 0.8, 0.8)
TOUGH = (0.6, 0.8, 0.8)
WIDE, HIGH = 2.08, 1.95


def left(start, shares):
    out = [start]
    for s in shares:
        out.append(out[-1] * s)
    return out


def panel(c, x0, mark, warm, words):
    at = frame(c, x0, 0, WIDE, HIGH, (0, 4), (0, 330), (), (0, 100, 200, 300))
    a, b = left(100, EVEN), left(300, warm)
    for k in range(4):
        for u, v, fill in ((0.3, a[k], tint("series1", 0.62)), (0.7, b[k], "series1")):
            p, q = at(k + u - 0.19, 0), at(k + u + 0.19, v)
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill=fill, color="series1", width=0.7)
            c.text((at(k + u, v)[0], q[1]), f"${v:.0f}$", pos="above", size="footnotesize", gap=1.6)
    for k in (0, 3):
        say(c, at(k + 0.5, 0)[0], -0.5, rf"\textbf{{{b[k] / a[k]:.3g}}}" if b[k] / a[k] < 2.9 else r"\textbf{3.0}")
    for k, one in enumerate(("start", "open", "spin", "cross")):
        say(c, at(k + 0.5, 0)[0], -0.14, one)
    c.arrow((at(0.5, 0)[0] + 0.2, -0.5), (at(3.5, 0)[0] - 0.26, -0.5), color="muted", width=0.9)
    say(c, x0 + WIDE / 2, -0.37, "ratio")
    say(c, x0 + WIDE / 2 + 0.04, HIGH + 0.2, mark + " " + words)


@figure(
    "f7-01-losses",
    size=(5.33, 3.1),
    alt=(
        "Pairs of columns at the start and after each of three steps. Panel a: the cool sample goes from 100 to 80, 64 "
        "and 51, the warm one from 300 to 240, 192 and 154. The ratio stays 3.0. Panel b: the cool sample is the same, "
        "the warm one goes from 300 to 180, 144 and 115, and the ratio falls to 2.25."
    ))
def losses(c):
    inch(c)
    panel(c, 0, "(a)", EVEN, "the same loss")
    panel(c, 2.62, "(b)", TOUGH, "warm cells open less well")
    for x, fill, words in ((1.0, tint("series1", 0.62), "25 °C"), (2.9, "series1", "37 °C")):
        c.polygon([(x, -0.8), (x + 0.14, -0.8), (x + 0.14, -0.68), (x, -0.68)], fill=fill, color="series1", width=0.7)
        say(c, x + 0.2, -0.745, words, pos="right", gap=0)
