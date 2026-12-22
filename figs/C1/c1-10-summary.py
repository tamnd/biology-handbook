"""C1, Chapter 10, fig:summary (summary.md). One picture in two halves. Left: the three threads at one scale, each
with its width and its one-word job. Right: a cell that puts them to work, a microtubule rail carrying a sac by motor
and a crawling front pushing out with actin, the crooked diffusion arrow set beside the smooth one. A scale bar in
nanometres on the left, in micrometres on the right. Our own drawing. Left half: one unit is one nanometre. Right
half: one unit is one micrometre."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import THREAD, MEMBRANE, WATER, bead, crooked, smooth_arrow, scalebar

CODE = "C1"

ACTIN, INTER, MT = 7.0, 10.0, 25.0      # the three widths, nanometres


def thread_actin(c, cx, y0, y1):
    r = ACTIN / 4
    amp = ACTIN / 2 - r
    for s in (1, -1):
        for y in np.arange(y0, y1, r * 1.05):
            x = cx + s * amp * np.cos(2 * np.pi * (y - y0) / 11.0)
            bead(c, (x, y), r, k=0.5 if s > 0 else 0.33)


def thread_inter(c, cx, y0, y1):
    ys = np.linspace(y0, y1, 60)
    sag = 1.6 * np.sin(np.pi * (ys - y0) / (y1 - y0))
    edge_l = np.stack([cx + sag - INTER / 2, ys], axis=1)
    edge_r = np.stack([cx + sag + INTER / 2, ys], axis=1)
    c.path(np.vstack([edge_l, edge_r[::-1]]), color=None, fill=tint(THREAD, 0.82), closed=True, smooth=True)
    for frac in (-0.5, -0.17, 0.17, 0.5):
        xs = cx + sag + frac * INTER + 0.14 * INTER * np.sin(2 * np.pi * (ys - y0) / 8.0 + frac * 8)
        c.path(np.stack([xs, ys], axis=1), color=THREAD, width=1.0, smooth=True)


def thread_mt(c, cx, y0, y1):
    inner = MT * 0.6
    wall = (MT - inner) / 2
    r = wall / 2
    for xc in (cx - inner / 2 - r, cx + inner / 2 + r):
        for y in np.arange(y0 + r, y1, 2 * r + 0.1):
            bead(c, (xc, y), r, k=0.5)
    for dx in (MT / 2, inner / 2, -inner / 2, -MT / 2):
        c.segment((cx + dx, y0), (cx + dx, y1), color=THREAD, width=0.8)


def width_mark(c, cx, w, y, text, job):
    c.arrow((cx - w / 2, y), (cx + w / 2, y), color="ink", width=0.7, both=True)
    c.label((cx, y), text, pos="below", gap=3, size="footnotesize")
    c.text((cx, y - 6.5), job, pos="below", color="accent", size="footnotesize")


def left_half(c):
    """The three threads at one scale, with their widths and one-word jobs. Units are nanometres."""
    y0, y1 = 14.0, 44.0
    ax, ix, mx = 4.0, 15.5, 36.0
    thread_actin(c, ax, y0, y1)
    thread_inter(c, ix, y0, y1)
    thread_mt(c, mx, y0, y1)
    c.text((ax, y1 + 2), "actin", pos="above", color=THREAD, size="footnotesize")
    c.text((ix, y1 + 2), "intermediate", pos="above", color=THREAD, size="footnotesize")
    c.text((mx, y1 + 2), "microtubule", pos="above", color=THREAD, size="footnotesize")
    width_mark(c, ax, ACTIN, y0 - 2, r"7\ \mathrm{nm}", "movement")
    width_mark(c, ix, INTER, y0 - 2, r"10\ \mathrm{nm}", "strength")
    width_mark(c, mx, MT, y0 - 2, r"25\ \mathrm{nm}", "rail")
    scalebar(c, (16.0, 2.0), 20, r"20\ \mathrm{nm}")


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


@figure("c1-10-summary", size=(5.0, 2.9), aspect="equal",
        alt="Two halves. Left, the three threads at one scale with a 20 nanometre bar: actin, a thin twisted cord, 7 "
            "nanometres, job movement; an intermediate filament, 10 nanometres, job strength; a microtubule, a hollow "
            "tube 25 nanometres, job rail. Right, a cell with a 5 micrometre bar: a microtubule rail carries a sac by "
            "motor along a rust-red smooth arrow, and a crawling front pushes out with actin along another smooth "
            "arrow, with a crooked blue arrow for diffusion set beside it.")
def summary(c):
    assert (ACTIN, INTER, MT) == (7.0, 10.0, 25.0)
    left_half(c)
    c.segment((53.0, 2.0), (53.0, 44.0), color="light", width=0.8, dash="dashed")
    cell(c, 57.0)
