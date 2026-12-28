"""F4, Chapter 9, fig:summary. The chapter on one picture: pool the six values, deal the two labels again, score the
gap between the group means, and count how many deals reach the real gap.
"""

from _f4_09 import CODE, NULL, POOL, mean, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A left-to-right flow of four steps joined by arrows, under a banner that reads if the treatment did nothing,"
       " the labels are ours to deal. Step one, pool the six, a single column of six dots. Step two, deal the labels,"
       " the same six dots, now three open and three filled in a mixed order. Step three, score the gap, the open dots"
       " and the filled dots in two columns with a line at each mean and an arrow between the lines. Step four, count"
       " the tail, a small histogram with its low bar at the far right shaded. A note below"
       " reads the one-sided p value is the share of deals that reach the real gap.")

OPEN, FILLED = [11, 14, 26], [17, 20, 23]          # one deal of the six lengths, with a gap of 3 mm
assert sorted(OPEN + FILLED) == POOL and mean(FILLED) - mean(OPEN) == 3
STEPS = (0.5, 1.71, 2.92, 4.13)
LABELS = ("pool the six", "deal the labels", "score the gap", "count the tail")
BASE = 0.72                                        # the height of the foot of each small drawing, in inches


def h(v):
    """The height of a length of v mm."""
    return BASE + 0.03 + 0.06 * (v - 11)


def pool_icon(c, x):
    for v in POOL:
        c.point((x, h(v)), r=1.8, color="muted")


def deal_icon(c, x):
    for v in POOL:
        c.point((x, h(v)), r=1.8, hollow=v in OPEN)


def score_icon(c, x):
    for v in OPEN:
        c.point((x - 0.22, h(v)), r=1.8, hollow=True)
    for v in FILLED:
        c.point((x + 0.22, h(v)), r=1.8)
    lo, hi = h(mean(OPEN)), h(mean(FILLED))
    c.segment((x - 0.34, lo), (x + 0.07, lo), width=1.0)
    c.segment((x - 0.07, hi), (x + 0.34, hi), width=1.0)
    c.path([(x, lo), (x, hi)], color="accent", width=0.9, arrow="<->")


def tail_icon(c, x):
    for val, cnt in NULL:
        bx, on = x + 0.045 * val, val == 9
        c.polygon([(bx - 0.035, BASE), (bx + 0.035, BASE), (bx + 0.035, BASE + 0.3 * cnt), (bx - 0.035, BASE + 0.3 * cnt)],
                  color="accent" if on else "ink", width=0.8, fill=tint("accent", 0.55) if on else None)


@figure("f4-09-summary", size=(w(0.9), 2.2), alt=ALT)
def summary(c):
    c.view(0, 4.64, 0, 2.08)                       # inches at print size
    c.text((2.32, 1.98), "if the treatment did nothing, the labels are ours to deal")
    for x, icon, label in zip(STEPS, (pool_icon, deal_icon, score_icon, tail_icon), LABELS):
        icon(c, x)
        c.text((x, 0.5), label, color="mutedtext")
    for xa, xb in zip(STEPS[:-1], STEPS[1:]):
        c.path([(xa + 0.3, h(18.5)), (xb - 0.5, h(18.5))], color="muted", width=1.1, arrow="->")
    c.text((2.32, 0.12), "the one-sided p value is the share of deals that reach the real gap", color="mutedtext")
