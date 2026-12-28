"""A1, Chapter 3, fig:a1-03-add-a-tip (07-how-many-trees.md). All rooted trees with two, three and four tips, made by tying one
new tip to each line of the smaller tree. The program makes the trees by the rule of the proof and counts them."""

from _a1_03 import say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
UNIT = {2: 0.34, 3: 0.24, 4: 0.17}


def tips(t):
    return [t] if isinstance(t, str) else tips(t[0]) + tips(t[1])


def grow(t, new):
    """The trees that come from t when `new` is tied to each of its lines, the stem last."""
    if isinstance(t, str):
        return [(t, new)]
    a, b = t
    return [(x, b) for x in grow(a, new)] + [(a, x) for x in grow(b, new)] + [(t, new)]


def draw(c, t, x0, top, step, new=None, width=1.3):
    """Draw t with its tips from x0 on at the height `top`. Returns the middle of each line, in the order of `grow`."""
    order, unit = tips(t), UNIT[len(tips(t))]
    for k, n in enumerate(order):
        say(c, x0 + step * k, top + 0.09, n, color="accent" if n == new else "ink")
    hot = []

    def node(s, k):
        """Place of the upper end of the line below s, and the middles of the lines above it."""
        if isinstance(s, str):
            return (x0 + step * k, top), []
        n = len(tips(s[0]))
        pa, ma = node(s[0], k)
        pb, mb = node(s[1], k + n)
        y = top - unit * (len(tips(s)) - 1)
        x = (pa[0] + pb[0]) / 2
        mids = []
        for p, part, m in ((pa, s[0], ma), (pb, s[1], mb)):
            path = [p, (p[0], y), (x, y)]
            (hot if part == new else mids).append(path)
        for q in mids:
            c.path(q, color="ink", width=width)
        return (x, y), ma + [(pa[0], (pa[1] + y) / 2)] + mb + [(pb[0], (pb[1] + y) / 2)]
    p, mids = node(t, 0)
    c.segment(p, (p[0], p[1] - 0.6 * unit), color="ink", width=width)
    for q in hot:
        c.path(q, color="accent", width=width + 0.7)
    return mids + [(p[0], p[1] - 0.3 * unit)]


def dots(c, places):
    for p in places:
        c.circle(p, 0.034, fill="white", color=tint("ink", 0.2), width=1.1)


@figure("a1-03-add-a-tip", size=(W, H), aspect="equal",
        alt="A drawing in three rows that reads from left to right. At the left stands the one tree with the two tips A and B;"
            " dots marked 1, 2 and 3 on its two branches and its stem show the three places for a new tip. Arrows lead to the "
            "three trees with the tips A, B and C, one in each row. Each of these has five dots, for the five places for tip "
            "D. To the right of each stand five trees with four tips, fifteen in all. In each of them the new branch of D is "
            "drawn in the accent colour.")
def add_a_tip(c):
    c.view(0, W, 0, H)
    rows = [2.98, 1.86, 0.74]
    head = H - 0.11
    say(c, 0.02, head, "1 tree", pos="right")
    say(c, 1.18, head, "3 trees", pos="right")
    say(c, 2.40, head, "15 trees", pos="right")
    first = draw(c, ("A", "B"), 0.17, rows[1] + 0.06, 0.34)
    dots(c, first)
    for (x, y), n, dx in zip(first, "123", (-0.10, 0.10, 0.10), strict=True):
        say(c, x + dx, y, n, color="mutedtext")
    threes, count = grow(("A", "B"), "C"), 0
    ymid = rows[1] - 0.16
    for r, t in enumerate(threes):
        top = rows[r]
        c.arrow((0.72, ymid + 0.28 * (1 - r)), (1.10, top - 0.18 + 0.02 * (r - 1)), color="muted", width=1.1)
        places = draw(c, t, 1.30, top, 0.25, new="C")
        dots(c, places)
        c.arrow((1.96, top - 0.24), (2.24, top - 0.24), color="muted", width=1.1)
        for k, f in enumerate(grow(t, "D")):
            draw(c, f, 2.45 + 0.603 * k, top, 0.132, new="D", width=1.1)
            count += 1
        if r:
            c.segment((1.18, top + 0.32), (W - 0.02, top + 0.32), color=tint("muted", 0.7), width=0.6)
    assert (len(threes), count) == (3, 15)
