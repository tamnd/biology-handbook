"""F5, Chapter 9, fig:f5-09-rings (section 3). Rings of equal V, and the hand table with steps of half a year that leaves
its ring."""

from _f5_09 import CODE, axes, heads, pair, sheet, solve, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.75)
STARTS = ((65, 10.0), (75, 10.1), (100, 10.35), (150, 11.18))      # hares at 20 lynx, and years for a turn


@figure("f5-09-rings", size=SIZE,
        alt="Left, four closed rings round the resting point at 50 hares and 20 lynx, with arrows that turn anticlockwise."
            " Right, one ring dashed, and points of a hand table that leave it and spiral outwards.")
def rings(c):
    sheet(c, *SIZE)
    for x, name in ((0, "(a)"), (2.72, "(b)")):
        words(c, x, 2.5, name, pos="right")
    f = axes(c, (0, 155), (0, 52), (0.32, 0.45, 2.42, 2.1), [(t, str(t)) for t in (0, 50, 100, 150)],
             [(t, str(t)) for t in (0, 20, 40)], "hares per km$^2$", "lynx per 100 km$^2$")
    for x0, turn in STARTS:
        run = solve(pair(), (x0, 20), turn)[:-1]
        c.path([f(*p) for p in run[::5]], closed=True, color="ink", width=1.6 if x0 == 100 else 0.9)
        heads(c, f, run, (0.1, 0.55) if x0 > 70 else (0.1,), width=1.2 if x0 == 100 else 0.9)
    c.point(f(50, 20), r=2.0)
    g = axes(c, (0, 155), (0, 52), (3.04, 0.45, 5.05, 2.1), [(t, str(t)) for t in (0, 50, 100, 150)],
             [(t, str(t)) for t in (0, 20, 40)], "hares per km$^2$", "lynx per 100 km$^2$")
    c.path([g(*p) for p in solve(pair(), (100, 20), 10.35)[:-1:5]], closed=True, color="ink", width=1.0, dash="dashed")
    s, hand = (100.0, 20.0), []
    for _ in range(20):
        hand.append(s)
        dx, dy = pair()(*s)
        s = (s[0] + dx / 2, s[1] + dy / 2)
    c.path([g(*p) for p in hand], color="accent", width=0.7)
    for p in hand:
        c.point(g(*p), r=1.7, color="accent")
    c.point(g(50, 20), r=2.0)
    words(c, *g(103, 17), "start", pos="right")
    words(c, *g(88, 44), "steps of", pos="right", color="accent")
    words(c, *g(88, 39), "half a year", pos="right", color="accent")
