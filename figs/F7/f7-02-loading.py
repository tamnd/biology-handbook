"""F7, Chapter 2, fig:f7-02-loading. Six lanes with X and Pgk1, before and after the division (made-up numbers)."""

from _f7_02 import CODE, PALE, band, inch, say  # noqa: F401
from bhb.figlib import figure

X = (100, 84, 114, 297, 289, 319)
P = (100, 105, 95, 110, 85, 110)
R = [round(a / b, 2) for a, b in zip(X, P, strict=True)]
assert R == [1.00, 0.80, 1.20, 2.70, 3.40, 2.90]
assert abs(sum(R[:3]) / 3 - 1) < 1e-9 and abs(sum(R[3:]) / 3 - 3) < 1e-9
assert min(X[3:]) == X[4] and max(R[3:]) == R[4]


@figure(
    "f7-02-loading",
    size=(5.29, 3.5),
    alt=(
        "Two strips of a blot with three cool and three warm lanes: X weak and then strong, Pgk1 even but for a "
        "weaker fifth band. Below, two charts. Left, X as measured, with warm culture 2 the lowest warm point at 289. "
        "Right, X divided by Pgk1, with warm culture 2 the highest at 3.40."
    ))
def loading(c):
    inch(c)
    xs = [0.95 + 0.56 * k + 0.2 * (k > 2) for k in range(6)]
    x0, x1 = xs[0] - 0.32, xs[-1] + 0.32
    for y, vals, color, name, top in ((2.75, X, "series1", "X", 319), (2.33, P, "muted", "Pgk1", 125)):
        c.rounded_rect(x0, y - 0.17, x1, y + 0.17, 0.02, fill=PALE, color="ink", width=0.8)
        for x, v in zip(xs, vals, strict=True):
            band(c, x, y, (v / top) ** (1 if color == "series1" else 1.8), 0.42, color, 0.2)
        say(c, x0 - 0.06, y, name, pos="left", gap=0)
    for g, t in ((0, "25"), (3, "37")):
        say(c, xs[g + 1], 3.27, f"{t} °C")
        c.segment((xs[g] - 0.22, 3.15), (xs[g + 2] + 0.22, 3.15), color="ink", width=0.8)
        for k in range(3):
            say(c, xs[g + k], 3.03, str(k + 1), color="series2" if (g, k) == (3, 1) else "ink")
    say(c, x1 + 0.08, 3.03, "culture", pos="right", gap=0)
    high = 1.35
    for left, vals, top, ticks, title, fmt in ((0.42, X, 350, (0, 100, 200, 300), "band of X", "{:.0f}"), (3.12, R, 3.85, (0, 1, 2, 3), "X divided by Pgk1", "{:.2f}")):
        c.arrow((left, 0), (left, high + 0.1), width=0.7)
        c.segment((left, 0), (left + 2.0, 0), width=0.7)
        for t in ticks:
            c.tick((left, high * t / top), (1, 0))
            c.label((left, high * t / top), str(t), pos="left", gap=3, size="footnotesize", tick=True)
        say(c, left + 1.0, high + 0.32, title)
        for g in (0, 3):
            m = sum(vals[g:g + 3]) / 3
            a = left + 0.18 + 0.3 * g
            c.segment((a, high * m / top), (a + 0.74, high * m / top), color="muted", width=0.9, dash="dashed")
            say(c, a + 0.37, -0.14, f"{25 if g == 0 else 37} °C")
        for k, v in enumerate(vals):
            p = (left + 0.25 + 0.3 * k, high * v / top)
            hot = k == 4
            c.circle(p, 0.05, fill="series2" if hot else "series1", color="white", width=0.5)
            if hot:
                low = v == min(vals[3:])
                c.text(p, fmt.format(v), pos="below" if low else "above", gap=5, color="series2")
