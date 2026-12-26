"""F4, Chapter 9, fig:summary. The chapter on one picture: pool the six values, deal the two labels again, score the
gap between the group means, and count how many deals reach the real gap.
"""

from _f4_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A left-to-right flow of four steps joined by arrows, under a banner that reads if the treatment did nothing,"
       " the labels are ours to deal. Step one, pool the six, a single column of six dots. Step two, deal the labels,"
       " the same points split into two groups with open and filled tags mixed. Step three, score the gap, two level"
       " lines with an up-and-down arrow between them for the difference of means. Step four, count the tail, a small"
       " histogram with its right-hand bar shaded. A note below reads the p value is the share of deals as wide as"
       " the real gap.")

YC = 2.1
STEPS = [1.0, 3.3, 5.6, 7.9]
LABELS = ["pool the six", "deal the labels", "score the gap", "count the tail"]


def pool_icon(c, x):
    for dy in (-0.5, -0.3, -0.1, 0.1, 0.3, 0.5):
        c.point((x, YC + dy), r=1.2)


def deal_icon(c, x):
    for dy, hollow in [(-0.5, True), (-0.3, False), (-0.1, True)]:
        c.point((x - 0.18, YC + dy), r=1.2, hollow=hollow)
    for dy, hollow in [(0.1, False), (0.3, True), (0.5, False)]:
        c.point((x + 0.18, YC + dy), r=1.2, hollow=hollow)


def score_icon(c, x):
    c.segment((x - 0.22, YC - 0.3), (x + 0.22, YC - 0.3), width=0.9)
    c.segment((x - 0.22, YC + 0.4), (x + 0.22, YC + 0.4), width=0.9)
    c.path([(x, YC - 0.3), (x, YC + 0.4)], color="accent", width=1.0, arrow="<->")


def tail_icon(c, x):
    for k, h in enumerate((0.25, 0.5, 0.75, 0.5, 0.95)):
        bx = x - 0.36 + k * 0.18
        shade = k == 4
        c.rounded_rect(bx - 0.06, YC - 0.5, bx + 0.06, YC - 0.5 + h, 0.02,
                       color="accent" if shade else "ink", width=0.9,
                       fill=tint("accent", 0.55) if shade else None)


ICONS = [pool_icon, deal_icon, score_icon, tail_icon]


@figure("f4-09-summary", size=(w(0.9), 3.0), aspect="auto", alt=ALT)
def summary(c):
    c.text((4.45, 3.5), "if the treatment did nothing, the labels are ours to deal", pos="center",
           size="footnotesize")
    for x, icon, label in zip(STEPS, ICONS, LABELS):
        icon(c, x)
        c.text((x, 0.9), label, pos="below", size="scriptsize", color="mutedtext")
    for xa, xb in zip(STEPS[:-1], STEPS[1:]):
        c.path([(xa + 0.6, YC), (xb - 0.6, YC)], color="muted", width=1.1, arrow="->")
    c.text((4.45, 0.1), "the p value is the share of deals as wide as the real gap", pos="center",
           size="scriptsize", color="mutedtext")
