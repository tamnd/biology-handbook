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

W, H = w(0.9), 2.85


def box(c, cx, cy, hw, hh, lines, shade=None):
    c.rounded_rect(cx - hw, cy - hh, cx + hw, cy + hh, 0.04, color="mutedtext", width=0.9,
                   fill=tint(shade, 0.78) if shade else None)
    top = cy + 0.085 * (len(lines) - 1)
    for k, (t, col) in enumerate(lines):
        c.text((cx, top - 0.17 * k), t, size="footnotesize", color=col)


@figure("f4-10-base-rate", size=(W, H), alt=ALT)
def base_rate(c):
    c.view(0, W, 0, H)
    q = W / 8
    y1, y2, y3, y4 = 2.69, 2.05, 1.35, 0.27
    h1, h3, h4 = 0.14, 0.21, 0.23
    root, dead, real = (W / 2, y1), (2 * q, y2), (6 * q, y2)
    fa, quiet, hit, miss = ((k * q, y3) for k in (1, 3, 5, 7))

    for a, b, ha, hb in ((root, dead, h1, h1), (root, real, h1, h1), (dead, fa, h1, h3), (dead, quiet, h1, h3),
                         (real, hit, h1, h3), (real, miss, h1, h3)):
        c.segment((a[0], a[1] - ha), (b[0], b[1] + hb), color="muted", width=1.0)
    for s, col in ((fa, "accent"), (hit, "ink")):
        c.path([(s[0], y3 - h3), (s[0], y4 + h4 + 0.02)], color=col, width=1.1, arrow="->")

    box(c, *root, 0.6, h1, [("1,000 tests", "ink")])
    box(c, *dead, 0.82, h1, [("900 do nothing", "ink")])
    box(c, *real, 0.82, h1, [("100 work", "ink")])
    box(c, *fa, 0.53, h3, [("45 significant", "accent"), ("false alarm", "mutedtext")], shade="accent")
    box(c, *quiet, 0.53, h3, [("855 not", "mutedtext"), ("significant", "mutedtext")])
    box(c, *hit, 0.53, h3, [("80 significant", "ink"), ("true hit", "mutedtext")])
    box(c, *miss, 0.53, h3, [("20 missed", "mutedtext")])
    box(c, W / 2, y4, W / 2 - 0.1, h4, [("125 significant: 80 hits + 45 false alarms", "ink"),
                                       ("45 in every 125 are false, more than a third", "accent")])
