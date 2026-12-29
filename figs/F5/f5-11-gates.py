"""F5, Chapter 11, fig:f5-11-gates (04-the-gates-of-the-spike.md). (a) The two states of a gate and a door with four of
them. (b) The gates n and the open doors n^4 for a step to 50 mV that ends after 8 ms, computed from the equations."""

from _f5_11 import CODE, K, axes, nums, run, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.95)


@figure("f5-11-gates", size=SIZE,
        alt="Panel a: two boxes, shut and open, with an arrow alpha to the right and an arrow beta to the left; under them"
            " a door with four bolts, one still shut. Panel b: a graph over 14 milliseconds, with the voltage at 50"
            " millivolts until 8 milliseconds. The line for n rises steeply from 0.32 to 0.85 and then falls. The line"
            " for n to the fourth power starts flat, rises to about 0.51, and falls at once when the voltage goes back.")
def gates(c):
    sheet(c, *SIZE)
    words(c, 0.0, 2.7, "(a)", pos="right")
    for x, name in ((0.5, "shut"), (1.65, "open")):
        c.rounded_rect(x - 0.35, 2.02, x + 0.35, 2.34, 0.08, width=1.0, fill=tint("ink", 0.95))
        words(c, x, 2.18, name)
    c.arrow((0.9, 2.25), (1.25, 2.25), width=1.0)
    c.arrow((1.25, 2.11), (0.9, 2.11), width=1.0)
    c.label((1.075, 2.27), r"\alpha", pos="above", gap=2)
    c.label((1.075, 2.09), r"\beta", pos="below", gap=2)
    # the door and its frame
    c.rounded_rect(0.35, 0.28, 1.25, 1.62, 0.02, width=1.0, fill=tint(K, 0.85))
    c.polygon([(1.31, 0.2), (1.47, 0.2), (1.47, 1.7), (1.31, 1.7)], width=1.0, fill=tint("ink", 0.8))
    c.path([(0.2, 0.28), (0.35, 0.28)], color="muted", width=0.8)
    for k, y in enumerate((1.42, 1.1, 0.78, 0.46)):
        out = k == 2
        x = 1.05 if out else 0.8
        c.polygon([(1.31, y - 0.065), (1.42, y - 0.065), (1.42, y + 0.065), (1.31, y + 0.065)], width=0.5, fill="white")
        c.rounded_rect(x - 0.02, y - 0.04, x + 0.36, y + 0.04, 0.02, width=0.9, fill="ink" if out else "white")
        for q in (0.86, 1.14):
            c.rounded_rect(q - 0.03, y - 0.07, q + 0.03, y + 0.07, 0.01, width=0.7, fill=tint("ink", 0.6))
    c.path([(1.5, 0.78), (1.62, 0.78)], color="muted", width=0.5)
    words(c, 1.65, 0.78, "still shut", pos="right")
    words(c, 2.42, 2.7, "(b)", pos="right")
    f = axes(c, (0, 14), (0, 1), (2.85, 0.5, 4.95, 2.28), nums(0, 4, 8, 12), nums(0, 0.5, 1), "milliseconds", "share open")
    c.polygon([f(0, 0), f(8, 0), f(8, 1), f(0, 1)], color=None, fill=tint("ink", 0.93))
    words(c, *f(4, 0.935), "held at 50 mV", size="footnotesize", color="mutedtext")
    up = run(50, 8, held=True)
    down = run(0, 6, held=True, state=up[-1][1:])
    sol = up[::4] + [(8 + q[0], *q[1:]) for q in down[::4]]
    c.path([f(q[0], q[4]) for q in sol], color="ink", width=1.3, dash="dashed")
    c.path([f(q[0], q[4] ** 4) for q in sol], color=K, width=1.6)
    c.label(f(9.5, 0.78), "n", pos="above right", gap=1)
    c.label(f(6.4, 0.39), "n^4", pos="below right", color=K, gap=1)
