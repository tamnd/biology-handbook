"""F7, Chapter 8, fig:f7-08-up-and-down. Four steps of fluorescence on a ladder of energy."""

import numpy as np
from _f7_08 import BLUE, CODE, GREEN, inch, lines, say, wave  # noqa: F401
from bhb.figlib import figure

PANELS = 4
LOW = (0.0, 0.1, 0.2)
HIGH = (1.15, 1.25, 1.35, 1.45)


def ladder(c, x):
    for ys in (LOW, HIGH):
        for k, y in enumerate(ys):
            c.segment((x - 0.42, y), (x + 0.42, y), color="ink" if k == 0 else "muted", width=1.8 if k == 0 else 0.8)


def electron(c, x, y):
    c.circle((x, y), 0.055, fill="ink", color="ink", width=0.4)


def ghost(c, x, y):
    c.circle((x, y), 0.055, fill="white", color="muted", width=0.8)


@figure(
    "f7-08-up-and-down",
    size=(5.29, 2.75),
    alt=(
        "Four panels with the same ladder: three close steps low down and four close steps high up. Panel 1: a blue "
        "wave comes in, and a dot jumps from the lowest step to the top step. Panel 2: the dot goes down by small "
        "steps to the lowest of the high steps, with small wavy marks for heat. Panel 3: the dot falls to a low step, "
        "and a green wave with a longer wavelength leaves. Panel 4: the dot is on the lowest step again."
    ))
def up_and_down(c):
    inch(c)
    xs = [0.75 + 1.32 * k for k in range(4)]
    for k, x in enumerate(xs):
        ladder(c, x)
        say(c, x, -0.24, ["(1)~up", "(2)~settle", "(3)~light back", "(4)~ready again"][k])
    x = xs[0]
    ghost(c, x, 0.0)
    c.arrow((x, 0.07), (x, 1.37), color=BLUE, width=1.6)
    electron(c, x, 1.45)
    wave(c, x - 0.62, x - 0.05, 0.68, 0.13, BLUE)
    x = xs[1]
    ghost(c, x - 0.25, 1.45)
    for i, (a, b) in enumerate(((1.45, 1.35), (1.35, 1.25), (1.25, 1.15))):
        c.arrow((x - 0.16 + 0.13 * i, a), (x - 0.1 + 0.13 * i, b), color="ink", width=1.0)
    electron(c, x + 0.27, 1.15)
    t = np.linspace(0, 1, 30)
    for dx in (-0.2, 0.0, 0.2):
        c.polyline(np.stack([x + dx + 0.025 * np.sin(4 * np.pi * t), 1.56 + 0.2 * t], axis=1), color="#B45309", width=1.0)
    say(c, x, 1.9, "heat")
    x = xs[2]
    ghost(c, x, 1.15)
    c.arrow((x, 1.08), (x, 0.28), color=GREEN, width=1.6)
    electron(c, x, 0.2)
    wave(c, x + 0.05, x + 0.64, 0.68, 0.17, GREEN)
    electron(c, xs[3], 0.0)
    c.arrow((0.08, 0.0), (0.08, 1.62), color="muted", width=1.0)
    say(c, 0.2, 1.75, "energy")
