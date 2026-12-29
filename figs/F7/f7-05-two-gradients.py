"""F7, Chapter 5, fig:f7-05-two-gradients. Three kinds of particle in a shallow and in a steep gradient, calculated."""

import numpy as np
from _f7_05 import CODE, GLASS, Tube, inch, lines, say  # noqa: F401
from bhb.figlib import figure

# (name, width in steps, density in g/cm3)
KINDS = (("large blue", 2.0, 1.19), ("small blue", 1.25, 1.19), ("large orange", 2.0, 1.24))
SHALLOW, STEEP = (1.04, 1.08), (1.10, 1.30)
HIGH, W = 2.05, 0.44


def places(gradient, times, n=4000):
    """How far each kind has come (0 is the top, 1 the bottom) at the times, from the rule of settling."""
    lo, hi = gradient
    end = max(times)
    out = {t: {} for t in times}
    for name, d, rho in KINDS:
        x = 0.0
        for k in range(n + 1):
            for t in times:
                if abs(k * end / n - t) < end / n / 2:
                    out[t][name] = x
            x = min(x + end / n * d * d * (rho - (lo + (hi - lo) * x)), 1.0)
    return [out[t] for t in times]


RACE = places(SHALLOW, (0.0, 1.05, 3.1))
REST = places(STEEP, (0.0, 30.0, 60.0))
assert RACE[1]["large orange"] > RACE[1]["large blue"] > 2 * RACE[1]["small blue"]
assert RACE[2]["large orange"] == RACE[2]["large blue"] == 1.0 > RACE[2]["small blue"]
assert abs(REST[1]["large blue"] - REST[1]["small blue"]) < 0.01 and abs(REST[1]["large orange"] - 0.7) < 0.01
assert all(abs(REST[1][k] - REST[2][k]) < 0.01 for k in REST[1])


def shade(rho):
    """The colour of sugar water: the denser, the darker."""
    k = (rho - 1.02) / 0.3
    a, b = np.array((250, 246, 238)), np.array((214, 188, 146))
    return "#" + "".join(f"{round(v):02X}" for v in a + k * (b - a))


def dot(c, x, y, name):
    if name == "large orange":
        c.polygon([(x, y + 0.046), (x + 0.043, y - 0.03), (x - 0.043, y - 0.03)], fill="series2", color="white", width=0.4)
    else:
        c.circle((x, y), 0.037 if name == "large blue" else 0.021, fill="series1", color="white", width=0.4)


def tube(c, x, y, gradient, at, rng):
    t = Tube(x, y, W, HIGH + 0.16, round_=True)
    lo, hi = gradient
    for k in range(26):
        t.fill(c, HIGH * (1 - (k + 1) / 26), HIGH * (1 - k / 26) + (0.004 if k else 0), shade(lo + (hi - lo) * (k + 0.5) / 26))
    fallen = [name for name, v in at.items() if v >= 1]
    bands = []
    for name, v in sorted(at.items(), key=lambda p: p[1]):
        if name not in fallen:
            if bands and abs(bands[-1][0] - v) < 0.02:
                bands[-1][1].append(name)
            else:
                bands.append((v, [name]))
    for v, names in bands:       # kinds that share a band stand side by side in it
        for j in range(2):
            for i in range(5):
                v0 = max(v, 0.045)
                dot(c, x - 0.156 + 0.078 * i + rng.uniform(-0.008, 0.008), y + HIGH * (1 - v0) + 0.04 * (2 * j - 1) + rng.uniform(-0.008, 0.008), names[(i + j) % len(names)])
    if fallen:
        spots = [(-0.075, 0.05), (0, 0.045), (0.075, 0.05), (-0.115, 0.1), (-0.04, 0.095), (0.04, 0.095), (0.115, 0.1), (-0.08, 0.145), (0, 0.143), (0.08, 0.145)]
        for k, (u, v) in enumerate(spots):
            dot(c, x + u, y + v, fallen[k % len(fallen)])
    t.draw(c)


@figure(
    "f7-05-two-gradients",
    size=(5.33, 3.55),
    alt=(
        "Six tubes in two groups of three, with bands of large blue, small blue and large orange particles. Panel a, the "
        "race: the large ones run ahead, and at the late time they lie in the pellet. Panel b, the place of rest: both "
        "blue kinds come to one band and orange to a lower one, and after twice the time the bands are where they were."
    ))
def gradients(c):
    inch(c)
    rng = np.random.default_rng(3)
    y = 0.72
    for x0, gradient, states, words, title in (
            (0.74, SHALLOW, RACE, ("start", "stopped|in time", "too late"), "(a) the race"),
            (3.54, STEEP, REST, ("start", "at rest", "twice|the time"), "(b) the place of rest")):
        for k, state in enumerate(states):
            x = x0 + 0.72 * k
            tube(c, x, y, gradient, state, rng)
            lines(c, (x, 0.5 if "|" in words[k] else 0.58), words[k])
        for rho, v in ((gradient[0], y + HIGH - 0.03), (gradient[1], y + 0.06)):
            say(c, x0 - W / 2 - 0.06, v, f"{rho:.2f}", pos="left", gap=0)
        say(c, x0 + 0.62, 0.12, title)
    for x, name, words in ((0.45, "large blue", "large, 1.19 g/cm³"), (2.15, "small blue", "small, 1.19 g/cm³"), (3.85, "large orange", "large, 1.24 g/cm³")):
        dot(c, x, 3.28, name)
        say(c, x + 0.1, 3.28, words, pos="right", gap=0)
