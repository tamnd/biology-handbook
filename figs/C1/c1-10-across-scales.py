"""C1, Chapter 10, fig:across-scales (07-the-same-trick-at-every-size.md). Five stops on a line of sizes, from one
motor to a whole arm. The same trick at every size: fuel turned into a step in one direction, a long smooth arrow set
against the short crooked arrow of a random walk. Not to scale across the stops. Our own drawing."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from bhb.figlib.bio import not_to_scale
from _c1_10 import PLASTID, THREAD, WATER, crooked, motor, neutrophil, rail


CODE = "C1"

STEP_NM = 8.0        # the step of a single motor, nanometres (svoboda1993)
TRANSPORT = 1.0      # transport inside a cell, about a micrometre a second (maday2014)
CRAWL = 18.0         # a white blood cell crawls about 18 micrometres a minute (skoge2016)

GAP = 8.5            # the gap between stops


@figure("c1-10-across-scales", size=(5.35, 2.35), alt="Five stops on a line of sizes, left to right, not to scale. One motor taking an 8 nanometre step along a "
            "filament. A chloroplast carried round a cell at about one micrometre a second. A white blood cell "
            "crawling along a surface at 18 micrometres a minute. A striped muscle fibre shortening. A whole arm "
            "lifting. At each stop a long rust-red smooth arrow marks the ordered motion, set against a short crooked "
            "arrow for a random walk.")
def across_scales(c):
    inches(c, 5.35, 2.35)
    y, xs = 1.3, [0.5 + 1.055 * k for k in range(5)]
    assert (STEP_NM, CRAWL) == (8.0, 18.0)
    for x, words in zip(xs, (r"a motor:\\8 nm a step", r"a chloroplast:\\a few µm/s", r"a white cell:\\18 µm/min", r"a muscle fibre\\shortens",
                             r"a whole\\arm lifts")):
        lines(c, (x, 0.82), words, pos="below", gap=0)
    for x in xs:
        crooked(c, (x - 0.17, 1.98), (x + 0.17, 1.98), amp=0.04, waves=3)
    # 1: a motor on its rail.
    x = xs[0]
    rail(c, (x - 0.42, y - 0.25), (x + 0.42, y - 0.25), 0.07)
    top = motor(c, (x - 0.1, y - 0.21), load=0.1, size=1.1)
    c.arrow((top[0] + 0.14, top[1]), (top[0] + 0.45, top[1]), color="accent", width=1.6)
    # 2: a chloroplast carried round a cell of waterweed.
    x = xs[1]
    c.rounded_rect(x - 0.4, y - 0.36, x + 0.4, y + 0.36, 0.08, fill=tint(PLASTID, 0.93), color="wall", width=1.8)
    for p in ((-0.28, 0.12), (-0.27, -0.14), (0.05, -0.25), (0.28, -0.12), (-0.08, 0.25)):
        c.polygon(shape.place(shape.blob(0.08, 0.055), (x + p[0], y + p[1]), 0 if abs(p[1]) > 0.2 else 90), fill=tint(PLASTID, 0.45), color=PLASTID, width=0.7)
    c.path(shape.spline(np.array([(x - 0.14, y - 0.06), (x - 0.12, y + 0.07), (x, y + 0.13), (x + 0.12, y + 0.07), (x + 0.14, y - 0.1)])), color="accent", width=1.6, arrow="->")
    # 3: a white blood cell.
    x = xs[2]
    neutrophil(c, (x - 0.14, y), 0.62, inside=False)
    c.arrow((x + 0.2, y), (x + 0.48, y), color="accent", width=1.6)
    # 4: a muscle fibre, with its stripes, and its longer shape before.
    x = xs[3]
    c.polygon(shape.place(shape.capsule(0.86, 0.17), (x, y + 0.2)), fill=None, color="muted", width=0.8, dash="dashed")
    c.rounded_rect(x - 0.33, y - 0.2, x + 0.33, y + 0.02, 0.06, fill=tint(THREAD, 0.75), color=THREAD, width=1.0)
    for u in np.arange(-0.27, 0.28, 0.06):
        c.segment((x + u, y - 0.19), (x + u, y + 0.01), color=THREAD, width=0.9)
    for q in (-1, 1):
        c.arrow((x + q * 0.47, y - 0.09), (x + q * 0.35, y - 0.09), color="accent", width=1.6)
    # 5: an arm from the side, the forearm lifted.
    x = xs[4]
    elbow = np.array([x - 0.12, y - 0.28])

    def fore(a):
        t = np.radians(a)
        d = np.array([np.cos(t), np.sin(t)])
        return [elbow, elbow + 0.17 * d, elbow + 0.36 * d, elbow + 0.45 * d, elbow + 0.55 * d]
    c.polygon(shape.tube(shape.spline(np.array(fore(-2)[1:])), 0.1), fill=None, color="muted", width=0.8, dash="dashed")
    upper = shape.tube(np.array([(x - 0.22, y + 0.42), (x - 0.19, y + 0.1), elbow]), 0.17)
    arm = shape.union([upper, shape.tube(np.array(fore(48)[:4]), 0.115), shape.blob(0.075, 0.075) + fore(48)[4] - 0.02], 0.02)
    c.polygon(arm, fill=tint("ink", 0.88), color="ink", width=1.1)
    arc = [elbow + 0.62 * np.array([np.cos(np.radians(a)), np.sin(np.radians(a))]) for a in range(6, 36, 4)]
    c.path(arc, color="accent", width=1.6, arrow="->")
    # The key for the two arrows.
    crooked(c, (0.12, 0.13), (0.46, 0.13), amp=0.04, waves=3)
    c.text((0.52, 0.13), "a random walk, going nowhere", pos="right", color=WATER, gap=0)
    c.arrow((2.95, 0.13), (3.35, 0.13), color="accent", width=1.6)
    c.text((3.41, 0.13), "motion in one direction", pos="right", color="accent", gap=0)
