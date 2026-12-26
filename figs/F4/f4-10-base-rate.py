"""F4, Chapter 10, fig:base-rate. A thousand tests with a base rate of one real in ten, a line at alpha equal to

zero point zero five, and power zero point eight. Of the one hundred and twenty-five significant results, forty-five,
more than a third, are false.
"""

from _f4_10 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A tree that starts from a box of one thousand tested treatments and splits into two branches. The left branch"
       " holds nine hundred treatments that do nothing; it splits again into forty-five called significant, the false"
       " alarms, and eight hundred and fifty-five called not significant. The right branch holds one hundred"
       " treatments that work; it splits into eighty called significant, the true hits, and twenty missed. At the"
       " bottom, the significant results gather: eighty true hits and forty-five false alarms, one hundred and"
       " twenty-five significant results in all, of which forty-five, more than a third, are false.")

SZ = "scriptsize"


def box(c, cx, cy, hw, hh, lines, shade=None):
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.05, color="mutedtext", width=0.9,
                   fill=tint(shade, 0.78) if shade else None)
    top = cy + 0.2 * (len(lines) - 1)
    for k, (t, col) in enumerate(lines):
        c.text((cx, top - 0.4 * k), t, pos="center", size=SZ, color=col)


@figure("f4-10-base-rate", size=(w(0.9), 3.6), aspect="auto", alt=ALT)
def base_rate(c):
    top = (5.0, 8.4)
    dead = (2.4, 6.3)
    real = (7.6, 6.3)
    fa = (1.1, 4.1)
    deadq = (3.6, 4.1)
    hit = (6.4, 4.1)
    miss = (8.9, 4.1)
    gather = (5.0, 1.5)

    for a, b in [(top, dead), (top, real), (dead, fa), (dead, deadq), (real, hit), (real, miss)]:
        c.segment((a[0], a[1] - 0.45), (b[0], b[1] + 0.45), color="muted", width=1.0)
    for s in (fa, hit):
        c.path([(s[0], s[1] - 0.45), (s[0], 2.3), (gather[0] - 1.5 + (0 if s is fa else 3.0), 2.3),
                (gather[0] - 1.5 + (0 if s is fa else 3.0), gather[1] + 0.5)],
               color="accent", width=0.9, arrow="->")

    box(c, *top, 1.3, 0.45, [("1,000 tests", "ink")])
    box(c, *dead, 1.2, 0.45, [("900 do nothing", "mutedtext")])
    box(c, *real, 1.2, 0.45, [("100 work", "mutedtext")])
    box(c, *fa, 1.0, 0.6, [("45 significant", "accent"), ("false alarm", "mutedtext")], shade="accent")
    box(c, *deadq, 1.1, 0.45, [("855 quiet", "mutedtext")])
    box(c, *hit, 1.0, 0.6, [("80 significant", "ink"), ("true hit", "mutedtext")])
    box(c, *miss, 1.0, 0.45, [("20 missed", "mutedtext")])
    box(c, *gather, 2.6, 0.7,
        [("125 significant: 80 hits + 45 false alarms", "ink"),
         ("45 in every 125 are false, more than a third", "accent")])
