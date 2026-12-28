"""L5, Chapter 13, fig:l5-13-stakes (05-a-pond-that-was-drained.md). The 28 estimates of the stakes in the line of 1977, one for each pair of walkers.

For each pair the numbers are (stakes seen by the first, by the second, by both), counted from the table `stake77` in the package mrds [@mrds2025]."""

from _l5_13 import BLUE, CODE, say, w  # noqa: F401
from bhb.figlib import figure

PANELS = 2
ALL = [(81, 48, 38), (81, 68, 60), (81, 51, 42), (81, 49, 43), (81, 72, 58), (81, 54, 47), (81, 84, 63), (48, 68, 34), (48, 51, 35), (48, 49, 38), (48, 72, 41), (48, 54, 36), (48, 84, 46), (68, 51, 40),
       (68, 49, 38), (68, 72, 55), (68, 54, 42), (68, 84, 58), (51, 49, 33), (51, 72, 46), (51, 54, 36), (51, 84, 48), (49, 72, 41), (49, 54, 39), (49, 84, 46), (72, 54, 48), (72, 84, 66), (54, 84, 53)]
NEAR = [(35, 25, 24), (35, 37, 33), (35, 24, 21), (35, 26, 25), (35, 32, 30), (35, 23, 23), (35, 36, 33), (25, 37, 23), (25, 24, 18), (25, 26, 20), (25, 32, 22), (25, 23, 18), (25, 36, 25), (37, 24, 23),
        (37, 26, 24), (37, 32, 31), (37, 23, 22), (37, 36, 34), (24, 26, 16), (24, 32, 22), (24, 23, 16), (24, 36, 24), (26, 32, 21), (26, 23, 18), (26, 36, 25), (32, 23, 22), (32, 36, 32), (23, 36, 23)]


def reckon(rows):
    return sorted((m + 1) * (c + 1) / (r + 1) - 1 for m, c, r in rows)


assert len(ALL) == len(NEAR) == 28
assert (round(reckon(ALL)[0]), round(reckon(ALL)[-1])) == (62, 108) and (round(reckon(NEAR)[0]), round(reckon(NEAR)[-1])) == (32, 40)
WIDE, HIGH = 2.45, 1.45
BASE = 0.34


def strip(p, rows, truth, ticks, lo, hi, apart):
    """Points on a line of numbers; points that would touch are put on top of each other."""
    def place(v):
        return 0.16 + (WIDE - 0.32) * (v - lo) / (hi - lo)
    p.view(0, WIDE, 0, HIGH)
    p.segment((0.06, BASE), (WIDE - 0.06, BASE), color="ink", width=1.0)
    for v in ticks:
        p.segment((place(v), BASE - 0.04), (place(v), BASE + 0.04), color="ink", width=1.0)
        say(p, place(v), BASE - 0.15, str(v), color="mutedtext")
    p.segment((place(truth), BASE), (place(truth), 1.16), color="ink", width=1.4)
    say(p, place(truth), 1.28, str(truth))
    done = []
    for v in reckon(rows):
        x, k = place(v), 0
        while any(abs(x - a) < apart and k == b for a, b in done):
            k += 1
        done.append((x, k))
        p.circle((x, BASE + 0.1 + 0.105 * k), 0.045, color="ink", width=0.5, fill="accent")


@figure("l5-13-stakes", size=(w(1), 1.75), panels=2,
        alt="Two panels with a point for each of 28 pairs of walkers. Panel a, all stakes: the points lie between 62 and 108, all to the left of an upright line at the true number, 150."
            " Panel b, stakes within 5 metres of the walkers: the points lie between 32 and 40, close to an upright line at 39, most of them a little to its left.")
def stakes(p1, p2):
    strip(p1, ALL, 150, (60, 90, 120), 50, 160, 0.095)
    p1.caption = "all stakes"
    strip(p2, NEAR, 39, (30, 35, 40), 29, 41, 0.095)
    p2.caption = "within 5 m"
