"""C1, Chapter 10, fig:summary (summary.md). One picture in two halves. Left: the three threads at one scale, each
with its width and its one-word job. Right: a cell that puts them to work, a microtubule rail carrying a sac by motor
and a crawling front pushing out with actin, the crooked diffusion arrow set beside the smooth one. A scale bar in
nanometres on the left, in micrometres on the right. Our own drawing. Left half: one unit is one nanometre. Right
half: one unit is one micrometre."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_10 import (MEMBRANE, THREAD, WATER, actin, crooked, lead, microtubule, motor, neutrophil, rail, rope, sac, scalebar)


CODE = "C1"

ACTIN, INTER, MT = 7.0, 10.0, 25.0      # the three widths, nanometres


def cell(c, x0):
    """A cell that puts the threads to work: a rail with a motor, and a crawling front. Units are micrometres."""
    cx, cy = x0 + 17.0, 24.0
    # the cell outline, a soft blob
    t = np.linspace(0, 2 * np.pi, 80)
    rr = 14.0 + 1.6 * np.sin(3 * t) + 1.2 * np.cos(2 * t)
    out = np.stack([cx + rr * np.cos(t), cy + 0.72 * rr * np.sin(t)], axis=1)
    c.path(out, color=MEMBRANE, width=1.3, fill=tint(MEMBRANE, 0.08), closed=True, smooth=True)
    # the microtubule rail, with a cargo sac carried by a motor (a long smooth arrow)
    r0, r1 = (cx - 6.0, cy + 2.0), (cx + 11.0, cy - 2.0)
    c.segment(r0, r1, color=THREAD, width=1.6)
    c.circle(((r0[0] + r1[0]) / 2, (r0[1] + r1[1]) / 2 + 1.4), 1.5, fill=tint(MEMBRANE, 0.4), color=MEMBRANE, width=0.9)
    smooth_arrow(c, (cx + 1.0, cy + 2.4), (cx + 8.0, cy + 0.8), color="accent", width=1.6)
    c.text((cx + 4.0, cy + 3.2), "rail and motor", pos="above", color="accent", size="footnotesize")
    # the crawling front on the left, pushing out with actin; diffusion set beside the ordered push
    fx = cx - 13.0
    for a in np.linspace(-0.6, 0.6, 7):
        c.segment((fx + 2.0, cy + a * 6), (fx - 1.5, cy + a * 9), color=THREAD, width=0.7)
    smooth_arrow(c, (fx + 1.0, cy + 4.5), (fx - 4.0, cy + 6.0), color="accent", width=1.5)
    crooked(c, (fx + 1.0, cy - 4.5), (fx - 2.5, cy - 5.5), amp=0.8, width=0.9)
    c.text((fx - 1.0, cy + 9.5), "crawling front, actin", pos="above", color="accent", size="footnotesize")
    c.text((fx - 1.0, cy - 7.0), "diffusion", pos="below", color=WATER, size="footnotesize")
    scalebar(c, (cx - 5.0, cy - 13.0), 5, r"5\ \mu\mathrm{m}")


@figure("c1-10-summary", size=(5.1, 2.7), aspect="equal",
        alt="Two halves. Left, the three threads at one scale with a 20 nanometre bar: actin, a thin twisted cord, 7 "
            "nanometres, job movement; an intermediate filament, 10 nanometres, job strength; a microtubule, a hollow "
            "tube 25 nanometres, job rail. Right, a cell with a 5 micrometre bar: a microtubule rail carries a sac by "
            "motor along a rust-red smooth arrow, and a crawling front pushes out with actin along another smooth "
            "arrow, with a crooked blue arrow for diffusion set beside it.")
def summary(c):
    inches(c, 5.1, 2.7)
    s, y0, y1 = 0.03, 1.02, 2.3            # inches for one nanometre
    assert (ACTIN, INTER, MT) == (7.0, 10.0, 25.0)
    at = (0.38, 1.2, 2.02)
    actin(c, at[0], y0, y1, ACTIN * s)
    rope(c, at[1], y0, y1, INTER * s, bow=0.06)
    microtubule(c, at[2], y0, y1, MT * s)
    for x, name, job, w in ((at[0], "actin", "movement", ACTIN), (at[1], "intermediate", "strength", INTER), (at[2], "microtubule", "rail", MT)):
        c.text((x, 2.4), name, pos="above", color=THREAD, gap=0)
        c.arrow((x - w * s / 2, 0.92), (x + w * s / 2, 0.92), color="ink", width=0.8, both=True)
        c.text((x, 0.89), f"{w:.0f} nm", pos="below", gap=1.0)
        c.text((x, 0.68), job, pos="below", color="accent", gap=0)
    scalebar(c, (1.2, 0.24), 20 * s, r"20\ \mathrm{nm}")
    c.segment((2.56, 0.1), (2.56, 2.5), color="muted", width=0.6, dash="dashed")
    # The right half: a cell from above, 20 micrometres long.
    mid, long = (3.72, 1.3), 2.0
    to = neutrophil(c, mid, long, nucleus=False)
    hub = to(-0.06, 0.02)
    c.circle(tuple(to(-0.2, 0.03)), 0.19, fill=tint("dna", 0.7), color="dna", width=0.8)
    c.circle(tuple(hub), 0.045, fill=tint(THREAD, 0.3), color=THREAD, width=0.6)
    end = to(0.22, 0.2)
    u = (end - hub) / np.hypot(*(end - hub))
    ang = np.degrees(np.arctan2(u[1], u[0]))
    for q in ((0.22, 0.2), (0.24, -0.14), (0.1, -0.26), (0.02, 0.26)):
        rail(c, hub, to(*q))
    load = motor(c, hub + 0.28 * u, angle=ang, load=0.075, size=0.8)
    c.arrow(tuple(load + 0.1 * u), tuple(load + 0.36 * u), color="ink", width=1.4)
    crooked(c, tuple(to(-0.2, -0.1)), tuple(to(-0.03, -0.17)), amp=0.05, waves=3)
    lead(c, (3.2, 2.12), tuple(load + 0.06 * np.array([-u[1], u[0]])))
    c.text((3.2, 2.12), "rail and motor", pos="above", color=THREAD, gap=1)
    lead(c, (4.35, 0.5), tuple(to(0.34, -0.22)))
    lines(c, (4.4, 0.5), r"crawling front,\\actin", pos="below", color="accent", gap=1)
    lead(c, (3.1, 0.72), tuple(to(-0.15, -0.14)))
    c.text((3.0, 0.72), "diffusion", pos="below", color=WATER, gap=1)
    scalebar(c, (3.05, 0.24), 0.1 * 5, r"5\ \mu\mathrm{m}")
    c.arrow((4.76, 1.3), (4.98, 1.3), color="accent", width=1.6)
