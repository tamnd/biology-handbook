"""F5, Chapter 11, fig:f5-11-channels (07-the-channels-came-later.md). A simulation of single sodium channels with three
gates m and one gate h, for a step from rest to 50 mV; the start value of the random numbers is fixed."""

import random

from _f5_11 import CODE, NA, axes, levels, nums, rates, run, sheet, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 3.2)
DT, UNTIL = 0.02, 6.0


def one(rng):
    """The state of one channel, open (1) or shut (0), at each time step."""
    (am, bm), (ah, bh), _ = rates(50)
    m0, h0, _ = levels(0)
    gates = [rng.random() < m0 for _ in range(3)] + [rng.random() < h0]
    out = []
    for _ in range(round(UNTIL / DT) + 1):
        out.append(int(all(gates)))
        for i, g in enumerate(gates):
            a, b = (am, bm) if i < 3 else (ah, bh)
            if rng.random() < (b if g else a) * DT:
                gates[i] = not g
    return out


@figure("f5-11-channels", size=SIZE,
        alt="Panel a: eight traces over 6 milliseconds, each for one simulated sodium channel, three of them with one"
            " square pulse and five flat. Panel b: the share of open channels in 10, 300 and 3,000 runs. The first is a jagged"
            " staircase, the last lies almost on the smooth line m cubed h, which peaks at 0.17.")
def channels(c):
    sheet(c, *SIZE)
    rng = random.Random(1951)
    runs = [one(rng) for _ in range(3000)]
    words(c, 0.0, 2.95, "(a)", pos="right")
    x0, x1 = 0.12, 2.25
    for i in range(8):
        y = 2.55 - 0.285 * i
        pts = []
        for k, s in enumerate(runs[i]):
            x = x0 + (x1 - x0) * k / (len(runs[i]) - 1)
            if pts and pts[-1][1] != y + 0.17 * s:
                pts.append((x, pts[-1][1]))
            pts.append((x, y + 0.17 * s))
        c.path(pts, color=NA, width=1.0)
    c.segment((x0, 0.42), (x1 + 0.1, 0.42), width=0.6, arrow="->")
    for t in (0, 2, 4, 6):
        p = (x0 + (x1 - x0) * t / 6, 0.42)
        c.tick(p, (0, 1))
        c.text(p, str(t), pos="below", size="footnotesize", gap=2.6, tick=True)
    words(c, (x0 + x1) / 2, 0.12, "milliseconds")
    words(c, 2.62, 2.95, "(b)", pos="right")
    words(c, 2.95, 2.95, "share of open channels", pos="right")
    sol = run(50, UNTIL, held=True)[::4]
    for j, n in enumerate((10, 300, 3000)):
        y0 = 2.13 - 0.855 * j
        last = j == 2
        f = axes(c, (0, 6), (0, 0.42 if j == 0 else 0.25), (3.05, y0, 5.0, y0 + 0.5), nums(0, 2, 4, 6) if last else [],
                 nums(0, 0.4) if j == 0 else nums(0, 0.2), "milliseconds" if last else "", "", over=0.08)
        c.path([f(k * DT, sum(r[k] for r in runs[:n]) / n) for k in range(len(runs[0]))], color=NA, width=0.9)
        c.path([f(q[0], q[2] ** 3 * q[3]) for q in sol], color="ink", width=0.9, dash="dashed")
        words(c, 5.0, y0 + 0.42, f"{n:,} runs", pos="left")
        if last:
            c.label(f(2.35, 0.075), "m^3h", pos="above right", gap=2)
