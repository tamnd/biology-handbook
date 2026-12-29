"""F5, Chapter 11, fig:f5-11-chapter-map (index.md). The path of the chapter with its seven stops."""

from _f5_11 import CODE, NA, channel, membrane, path_map, run, squid, w  # noqa: F401
from bhb.figlib import figure


def animal(z):
    squid(z.c, *z.at((-0.3, 0)), 0.6 * z.k, width=0.55, nerves=0)


def circuit(z):
    z.path([(-0.17, -0.17), (-0.17, 0.17), (0.17, 0.17), (0.17, 0.09)], width=0.9)
    z.path([(-0.17, -0.17), (0.17, -0.17), (0.17, -0.09)], width=0.9)
    z.path([(0.17, 0.09)] + [(0.17 + 0.045 * (-1) ** k, 0.075 - 0.03 * k) for k in range(6)] + [(0.17, -0.09)], width=0.9)
    z.path([(-0.17, 0.03), (-0.17, -0.03)], color="white", width=3)
    for y in (0.025, -0.025):
        z.path([(-0.24, y), (-0.1, y)], width=1.1)


def step(z):
    z.path([(-0.25, -0.13), (-0.12, -0.13), (-0.12, 0.13), (0.25, 0.13)], width=1.3)


def gates(z):
    z.path([(-0.24, -0.17), (-0.24, 0.17)], width=1.0)
    for k in range(4):
        y = 0.135 - 0.09 * k
        x = 0.1 if k == 2 else -0.06
        z.path([(x - 0.12, y), (x + 0.1, y)], width=2.2)
    z.path([(0.09, -0.17), (0.09, 0.17)], width=1.0)


def spike(z):
    sol = run(15, 8, dt=0.02)[::2]
    z.path([(-0.25 + 0.5 * q[0] / 8, -0.13 + 0.0031 * q[1]) for q in sol], width=1.2)


def runner(z):
    for s in (1, -1):
        z.path([(-0.27, 0.07 * s), (0.27, 0.07 * s)], width=1.0)
    z.path([(-0.17, 0), (0.18, 0)], width=1.2, arrow="->")
    z.path([(-0.09, 0.12), (-0.03, 0.12), (0.0, 0.24), (0.03, 0.12), (0.09, 0.12)], width=0.9)


def protein(z):
    x, y = z.at((0, 0))
    membrane(z.c, x - 0.19, x + 0.19, y, holes=[x], thick=0.17, half=0.09, step=0.06)
    channel(z.c, x, y, "ink", thick=0.17, half=0.09, k=0.6)


STOPS = [
    (animal, ["A squid with", "a giant nerve"]),
    (circuit, ["The membrane", "as a circuit"]),
    (step, ["The voltage", "held still"]),
    (gates, ["The gates", "of the spike"]),
    (spike, ["The four", "equations run"]),
    (runner, ["How fast", "it runs"]),
    (protein, ["The channels", "came later"]),
]


@figure("f5-11-chapter-map", size=(w(0.9), 2.45),
        alt="A path with seven stops in two rows: a squid, a circuit, a step of voltage, four gates of which one is shut,"
            " a spike, an axon with an arrow, and a channel in a membrane.")
def chapter_map(c):
    path_map(c, STOPS)
