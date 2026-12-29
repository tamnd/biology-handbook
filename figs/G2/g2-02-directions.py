"""G2, Chapter 2, fig:g2-02-directions. Two ways to lay two strands, the neighbour pairs that each makes equal, and the counts of Josse and co-workers (1961)."""

from _g2_02 import FAINT, PAIR, PALE, STRAND, fill, head, inch, part, say, w
from bhb.figlib import figure

W, H = w(1), 3.42
# shares of the sixteen neighbour pairs in DNA of Mycobacterium phlei, read from 5' to 3', in percent
SEEN = {"AG": 4.5, "CT": 4.5, "TC": 6.1, "GA": 6.5, "GT": 6.0, "AC": 6.4, "TA": 1.2, "AT": 3.1}
OPPOSITE = (("AG", "CT"), ("GA", "TC"), ("GT", "AC"))
SAME = (("AG", "TC"), ("GA", "CT"), ("TA", "AT"))
for x, y in OPPOSITE:
    assert y == "".join(PAIR[b] for b in reversed(x))
for x, y in SAME:
    assert y == "".join(PAIR[b] for b in x)


@figure("g2-02-directions", size=(W, H), aspect="equal",
        alt=("Two rows. Upper row, opposite directions: under the strand with A and G the lower strand runs from right to left and reads C, "
        "T. Beside it stand pairs of dots on a scale of shares in percent: AG and CT fall together at 4.5, GA and TC lie at 6.5 and "
        "6.1, GT and AC at 6.0 and 6.4. Lower row, the same direction: the lower strand reads T, C, and the dots are far apart: AG 4.5 "
        "and TC 6.1, GA 6.5 and CT 4.5, TA 1.2 and AT 3.1."))
def directions(c):
    inch(c, W, H)
    x0, wide, full = 3.12, 2.02, 7.0

    def px(v):
        return x0 + wide * v / full
    for y, title, back, groups in ((2.52, "opposite directions", True, OPPOSITE), (1.04, "the same direction", False, SAME)):
        c.path([(0.02, y - 0.66), (W - 0.02, y - 0.66), (W - 0.02, y + 0.78), (0.02, y + 0.78)], closed=True, fill=FAINT if back else "white", color=FAINT, width=0.8)
        head(c, 0.14, y + 0.62, title, "right")
        # the two strands
        a, b = 0.42, 1.60
        for k, base in enumerate("AG"):
            x = 0.62 + 0.40 * k
            mid = y + 0.36 - 0.72 * part(base)
            for one, y1, y2 in ((base, mid, y + 0.36), (PAIR[base], mid, y - 0.36)):
                c.path([(x, y1), (x + 0.36, y1), (x + 0.36, y2), (x, y2)], closed=True, fill=fill(one), color="white", width=0.8)
                c.text((x + 0.18, (y1 + y2) / 2), r"\strut " + one, pos="center")
        c.arrow((a, y + 0.41), (b, y + 0.41), color=STRAND[0], width=2.6)
        c.arrow(*(((b, y - 0.41), (a, y - 0.41)) if back else ((a, y - 0.41), (b, y - 0.41))), color=STRAND[1], width=2.6)
        for sign, left in ((1, "5'"), (-1, "3'" if back else "5'")):
            say(c, a - 0.05, y + sign * 0.41, left, "left")
            say(c, b + 0.05, y + sign * 0.41, "3'" if left == "5'" else "5'", "right")
        # the counts
        for v in (0, 2, 4, 6):
            c.path([(px(v), y - 0.62), (px(v), y + 0.50)], color=PALE, width=0.5)
        for k, (one, two) in enumerate(groups):
            yy = y + 0.36 - 0.38 * k
            p, q = px(SEEN[one]), px(SEEN[two])
            c.path([(p, yy), (q, yy)], color="ink", width=1.4)
            same = abs(p - q) < 0.02
            c.circle((p, yy), 0.055, fill="ink", color="ink", width=0.9)
            c.circle((q, yy), 0.055 if not same else 0.085, fill="white" if not same else None, color="ink", width=1.1)
            say(c, x0 - 0.12, yy, one + r"\enspace " + two, "left")
    for v in (0, 2, 4, 6):
        c.text((px(v), 0.27), f"${v}$", pos="center")
    say(c, x0 + wide / 2, 0.08, "share of all neighbour pairs (percent)")
