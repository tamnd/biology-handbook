"""G2, Chapter 2, fig:g2-02-fibre. A double helix with its three measures, and the pattern of X-ray spots that is calculated from it.

The pattern: two coaxial helices of points at the radius 1.0 nm, pitch 3.4 nm, ten points in a turn, displaced along the axis by three eighths of the pitch.
Strength on layer line l at the distance R from the middle line: sum over the Bessel orders n = l + 10 m of J_n(2 pi R r)^2, times 4 cos^2(3 pi l / 8).
It is a calculation from the model and not a trace of any photograph."""

import numpy as np

from _g2_02 import FAINT, PALE, STRAND, inch, paint, say, tube_items, w
from bhb.figlib import figure

W, H = w(1), 3.50
R0, PITCH, RISE = 1.0, 3.4, 0.34
S = 0.76                                # inches in a nanometre, for the helix
K = 0.52                                # inches in 1/nm, for the pattern


def bessel(n, x):
    """J_n(x) from its integral."""
    t = (np.arange(400) + 0.5) * np.pi / 400
    return np.cos(n * t[None, :] - np.asarray(x)[:, None] * np.sin(t)[None, :]).mean(axis=1)


def strength(l, r):
    x = 2 * np.pi * r * R0
    total = sum(bessel(abs(l + 10 * m), x) ** 2 for m in (-2, -1, 0, 1, 2))
    return total * 4 * np.cos(3 * np.pi * l / 8) ** 2


@figure("g2-02-fibre", size=(W, H), aspect="equal",
        alt=("Two drawings. On the left a double helix of two thin bands, with a grey ball for each phosphate. Three measures are marked: a "
        "full turn is 3.4 nanometres high, the step from ball to ball is 0.34, and the balls lie 1.0 from the middle line. On the right "
        "a pattern of black marks on level lines, the same above and below the middle. The marks move outward from line 1 to line 5 and "
        "form a cross. Line 4 is empty. On line 10 a strong mark stands on the middle line."))
def fibre(c):
    inch(c, W, H)
    ax, y0, turns = 1.40, 0.16, 1.12
    items, balls = [], ([], [])
    c.path([(ax, 0.05), (ax, H - 0.12)], color="muted", width=0.7, dash="dashed")
    for j, shift in enumerate((0.0, 3 / 8 * PITCH)):
        def place(z, shift=shift):
            t = 2 * np.pi * (z - shift) / PITCH + 0.35         # right-handed: the front rises from lower left to upper right
            return np.stack([ax + S * R0 * np.sin(t), y0 + S * z, S * R0 * np.cos(t)], axis=-1)
        items += tube_items(place(np.linspace(0, PITCH * turns, 160)), STRAND[j], 4.0)
        for n in range(int(PITCH * turns / RISE) + 1):
            p = place(np.array(n * RISE))
            balls[j].append(p)
            items.append((p[2] + 0.12, lambda c, p=p, j=j: c.circle(p[:2], 0.065, fill=STRAND[j], color="ink", width=0.6)))
    paint(c, items)

    def measure(p, q):
        c.arrow(p, q, color="ink", width=0.8, both=True)
    # one turn, on the left: a ball and the ball ten steps above it
    a, b = balls[0][0], balls[0][10]
    assert abs(b[1] - a[1] - S * PITCH) < 1e-6
    x = 0.42
    for p in (a, b):
        c.path([(x - 0.06, p[1]), (p[0] - 0.09, p[1])], color="muted", width=0.6)
    measure((x, a[1]), (x, b[1]))
    say(c, x - 0.05, (a[1] + b[1]) / 2 + 0.09, "$3.4$", "left")
    say(c, x - 0.05, (a[1] + b[1]) / 2 - 0.09, "nm", "left")
    # one step, on the right
    a, b = balls[0][2], balls[0][3]
    x = 2.32
    for p in (a, b):
        c.path([(p[0] + 0.09, p[1]), (x + 0.06, p[1])], color="muted", width=0.6)
    measure((x, a[1]), (x, b[1]))
    say(c, x + 0.05, (a[1] + b[1]) / 2, "$0.34$ nm", "right")
    # the radius
    p = balls[1][6]
    measure((ax, p[1]), (p[0] + (0.08 if p[0] < ax else -0.08), p[1]))
    say(c, x, p[1], "$1.0$ nm", "right")
    # the pattern
    x0, ym = 4.18, H / 2
    rr = np.linspace(0, 1.72, 300)
    fall = np.exp(-(rr / 1.15) ** 2)                           # the marks fade outward, as in any fibre
    top = max((strength(l, rr) * fall).max() for l in (2, 3, 8))
    for u, v in ((-1, 1), (1, 1)):                              # the two arms of the cross
        c.path([(x0 - u * 0.62, ym - v * 0.80), (x0 + u * 0.62, ym + v * 0.80)], color=FAINT, width=16.0)
    for l in range(-10, 11):
        y = ym + K * l / PITCH
        c.path([(x0 - 0.92, y), (x0 + 0.92, y)], color=PALE, width=0.4)
        i = strength(l, rr) * fall / top
        half = 0.066 * np.clip((i - 0.07) / 0.93, 0, 1.0) ** 0.6
        full = np.concatenate([half[::-1], half[1:]])
        x = np.concatenate([-rr[::-1], rr[1:]]) * K + x0
        on = np.flatnonzero(full > 0)
        for run in np.split(on, np.flatnonzero(np.diff(on) > 1) + 1):
            if len(run) > 3:
                up, down = np.stack([x[run], y + full[run]], 1), np.stack([x[run][::-1], y - full[run][::-1]], 1)
                c.path(np.concatenate([up, down]), closed=True, fill="ink", color="ink", width=0.2)
        if l in (1, 2, 3, 4, 5, 10):
            c.text((x0 + 1.02, y), f"${l}$", pos="center", size="footnotesize")
