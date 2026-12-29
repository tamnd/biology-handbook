"""A2, Chapter 6, fig:a2-06-knee-strip (04-a-knee-that-kicks.md). The knee reflex in five steps. The leg has the lengths of an adult, and the slice of the cord is drawn much too large. The times are the sums of the budget in the section."""

import numpy as np

from _a2_06 import BONE, GREY, MEAT, SKIN, WOOD, cord, hammer, head, line, oval, say, tube, w
from bhb.figlib import figure

W, H = w(1), 2.62
K = 0.67                       # the size of the leg
PANELS = 5
STEPS = (0.6, 7.75, 0.7, 7.75, 0.9)            # milliseconds: receptor, way in, synapse, way out, nerve to muscle
ENDS = np.cumsum(STEPS)
SHOWN = ("0.6", "8.4", "9.1", "16.8", "17.7")
assert all(abs(a - float(b)) < 0.06 for a, b in zip(ENDS, SHOWN, strict=True)), ENDS
NAMES = ("stretch", "in", "across", "out", "pull")
Q = (W - 0.04 - 4 * 0.06) / 5


def leg(c, x0, state):
    """The leg on the seat with its bones and the muscle on the front of the thigh. Returns three points: where the fibre of the spindle starts, where the motor fibre ends and where the hammer hits."""
    at = lambda *pts: [(x0 + 0.13 + K * u, 0.37 + K * (v - 0.27)) for u, v in pts]        # noqa: E731
    limb = lambda pts, wide: tube(at(*pts), K * np.asarray(wide))                          # noqa: E731
    k = np.array([0.68, 0.96])
    out = np.radians(-90 + (35 if state == "kick" else 0))
    u, n = np.array([np.cos(out), np.sin(out)]), np.array([-np.sin(out), np.cos(out)])
    foot = k + 0.62 * u
    c.polygon(at((0.02, 0.70), (0.44, 0.70), (0.44, 0.80), (0.02, 0.80)), fill=WOOD, color="ink", width=0.9)
    c.polygon(limb([(0.03, 0.98), (0.36, 0.98), k + (-0.06, 0.0), k + 0.14 * u, k + 0.34 * u, foot], (0.36, 0.35, 0.29, 0.23, 0.20, 0.13)), fill=SKIN, color="ink", width=1.0)
    c.polygon(limb([foot - 0.03 * u - 0.05 * n, foot + 0.03 * u + 0.07 * n, foot + 0.03 * u + 0.21 * n], (0.10, 0.10, 0.06)), fill=SKIN, color="ink", width=1.0)
    c.polygon(limb([(0.04, 0.92), k + (-0.08, -0.04)], 0.065), fill=BONE, color="ink", width=0.6)
    c.polygon(limb([k + 0.07 * u - 0.01 * n, k + 0.56 * u - 0.01 * n], 0.065), fill=BONE, color="ink", width=0.6)
    cap = k + 0.077 * n + (0.02, 0.05) if state != "kick" else k + (0.07, 0.075)
    thick = 0.17 if state == "kick" else 0.105
    c.polygon(limb([(0.05, 1.03), (0.13, 1.07), (0.32, 1.085), (0.50, 1.07), cap], (0.03, 0.09, thick, 0.07, 0.03)), fill="accent" if state in ("stretch", "kick") else MEAT, color="ink", width=0.8)
    c.path(at(cap, k + 0.15 * u + 0.075 * n), color="ink", width=1.8)
    c.polygon(oval(*at(cap)[0], 0.032), fill=BONE, color="ink", width=0.7)
    return at((0.40, 1.09), (0.24, 1.09), k + 0.09 * u + 0.10 * n)


@figure("a2-06-knee-strip", size=(W, H), aspect="equal",
        alt="Five panels with a bent leg that hangs from a seat, and a slice of the spinal cord above it. Panel 1: a hammer touches the tendon below the kneecap and the muscle on the "
            "front of the thigh is stretched. Panel 2: an accent coloured line runs from the muscle up to the back of the cord slice. Panel 3: in the enlarged cord slice the line "
            "meets a motor cell. Panel 4: an accent coloured line runs from the front of the cord slice down to the muscle. Panel 5: the muscle is thick and short and the lower leg "
            "points forward. Below the panels stand the times 0.6, 8.4, 9.1, 16.8 and 17.7 milliseconds.")
def strip(c):
    c.view(0, W, 0, H)
    for i in range(5):
        x0 = 0.02 + i * (Q + 0.06)
        c.rounded_rect(x0, 0.30, x0 + Q, H - 0.02, 0.06, color="muted", width=0.8, fill="white")
        head(c, x0 + Q / 2, H - 0.16, f"{i + 1}~{NAMES[i]}")
        say(c, x0 + Q / 2, 0.14, f"{SHOWN[i]} ms")
        if i == 2:
            end, enter, cell, leave = cord(c, x0 + 0.30, 1.40, 0.24, left=False)
            line(c, (x0 + 0.82, 1.38), (x0 + 0.67, 1.55), (x0 + 0.57, 1.61), tuple(enter), tuple((enter + cell) / 2 + (0.0, 0.02)), tuple(cell + (0.0, 0.05)), color="accent", width=2.2)
            c.circle(tuple(cell), 0.045, fill="ink", color="ink")
            say(c, x0 + Q / 2, 0.84, "motor")
            say(c, x0 + Q / 2, 0.68, "cell")
            c.path([(x0 + Q / 2 - 0.04, 0.94), tuple(cell - (0.0, 0.06))], color="ink", width=0.6)
            say(c, x0 + Q / 2, 1.96, "back root")
            c.path([(x0 + Q / 2 + 0.04, 1.87), (x0 + 0.57, 1.66)], color="ink", width=0.6)
            continue
        start, stop, tap = leg(c, x0, {0: "stretch", 4: "kick"}.get(i, "rest"))
        end, enter, cell, leave = cord(c, x0 + 0.26, 1.92, 0.155, left=False)
        if i == 0:
            hammer(c, tap[0], tap[1], 0.40, 14)
        if i == 1:
            line(c, start, (x0 + 0.58, 1.22), (x0 + 0.78, 1.55), (x0 + 0.66, 1.90), (x0 + 0.47, 2.06), tuple(enter), color="accent", width=2.0, arrow="->")
        if i == 3:
            line(c, tuple(leave), (x0 + 0.50, 1.80), (x0 + 0.68, 1.72), (x0 + 0.68, 1.42), (x0 + 0.42, 1.14), (stop[0], stop[1] + 0.03), color="accent", width=2.0, arrow="->")
