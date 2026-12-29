"""M1, Chapter 6, fig:m1-06-oily-core (section 3). A slice through ribonuclease A, entry 7RSA, and the free share of each of its 124 side chains."""

import numpy as np

from _m1_06 import GREY, MINUS, OILY, PLUS, POLAR, exposure, inch, lead, looking, native, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.35
LOOK = {"oily": (OILY, "series1"), "polar": (POLAR, "series2"), "+": (PLUS, "series3"), "-": (MINUS, "series4")}


def family(letter):
    return "+" if letter in "KR" else "-" if letter in "DE" else "oily" if letter in "AVLIMFWPC" else "polar"


@figure("m1-06-oily-core", size=(W, H), aspect="equal",
        alt="Left: a slice through ribonuclease A with each atom as a disc. The discs of oily side chains fill the middle. Discs of polar and charged side chains, the charged "
            "ones with plus and minus signs, lie mostly at the rim. Right: a plot of the free share of each side chain, from 0 to 100 percent, in three columns. Most of the 45 oily "
            "side chains lie near 0. The 55 polar ones and the 24 charged ones spread over the whole height, with few near 0. A short bar marks the middle value of each column: 6, 48 and 57 percent.")
def core(c):
    inch(c)
    c.view(0, W, 0, H)
    chain, letter, _ = native()
    rot, mid = looking(chain)
    s, at = 0.057, np.array([1.47, 1.72])
    todo = []
    for n, atoms in chain.items():
        for name, p in atoms.items():
            q = rot @ (p - mid)
            if abs(q[2] - DEPTH) < 2.6:
                back = name in ("N", "CA", "C", "O", "OXT")
                todo.append((q[2], q[:2], n, name, None if back else family(letter[n])))
    for _, q, _n, name, f in sorted(todo, key=lambda t: t[0]):
        fill, rim = LOOK[f] if f else (tint("muted", 0.82), GREY)
        c.circle(at + s * q, s * 1.75, fill=fill, color=rim, width=0.6)
    for _, q, n, name, f in todo:
        if (letter[n], name) in {("K", "NZ"), ("R", "CZ"), ("D", "CG"), ("E", "CD")}:
            say(c, *(at + s * q), "$+$" if f == "+" else "$-$")
    # the key
    y = 0.17
    for x, f, t in ((0.12, "oily", "oily"), (0.80, "polar", "polar"), (1.55, "+", "charged")):
        c.circle((x, y), 0.075, fill=LOOK[f][0], color=LOOK[f][1], width=0.8)
        if f == "+":
            c.circle((x + 0.17, y), 0.075, fill=MINUS, color="series4", width=0.8)
            say(c, x, y, "$+$")
            say(c, x + 0.17, y, "$-$")
        say(c, x + (0.29 if f == "+" else 0.11), y, t, pos="right")
    # the plot
    x0, x1, y0, y1 = 3.18, W - 0.05, 0.42, 2.92
    for t in (0, 25, 50, 75, 100):
        yy = y0 + t / 100 * (y1 - y0)
        c.path([(x0, yy), (x1, yy)], color="light", width=0.5)
        say(c, x0 - 0.05, yy, str(t), pos="left")
    say(c, x0 - 0.42, y1 + 0.27, r"free share in \%", pos="right")
    cols = {"oily": (0.49, "oily"), "polar": (1.22, "polar"), "charged": (1.78, "charged")}
    for g, (dx, t) in cols.items():
        vals = sorted((e, lt) for _, lt, grp, e in exposure() if grp == g)
        lines = {}
        for e, lt in vals:                       # 40 rows of dots, each 2.5 percent high
            lines.setdefault(min(int(e * 40), 39), []).append(lt)
        for k, row in lines.items():
            yy = y0 + (k + 0.5) / 40 * (y1 - y0)
            for i, lt in enumerate(row):
                fill, rim = LOOK[family(lt)]
                c.circle((x0 + dx + 0.050 * (i - (len(row) - 1) / 2), yy), 0.0235, fill=fill, color=rim, width=0.5)
        m = float(np.median([e for e, _ in vals]))
        yy = y0 + m * (y1 - y0)
        c.path([(x0 + dx - 0.25, yy), (x0 + dx + 0.25, yy)], color="white", width=3.4)
        c.path([(x0 + dx - 0.25, yy), (x0 + dx + 0.25, yy)], color="ink", width=1.8)
        say(c, x0 + dx, y0 - 0.19, t)


DEPTH = 0.0
