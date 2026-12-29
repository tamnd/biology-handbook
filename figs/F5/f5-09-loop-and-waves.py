"""F5, Chapter 9, fig:f5-09-loop-and-waves (section 2). One run of the example, against time and in the phase plane."""

from _f5_09 import CODE, HUNTER, PREY, axes, heads, pair, sheet, solve, w, words  # noqa: F401
from bhb.figlib import figure

SIZE = (w(1), 2.4)
TURN = 10.35         # years, the time of this loop


@figure("f5-09-loop-and-waves", size=SIZE,
        alt="Left, a solid curve for hares and a dashed one for lynx swing over 25 years, the lynx about two years later."
            " Right, the same run is one closed loop round a point at 50 hares and 20 lynx.")
def loop_and_waves(c):
    sheet(c, *SIZE)
    words(c, 0, 2.16, "(a)", pos="right")
    words(c, 3.02, 2.16, "(b)", pos="right")
    run = solve(pair(), (100, 20), 25)
    f = axes(c, (0, 25), (0, 110), (0.42, 0.45, 2.75, 1.75), [(t, str(t)) for t in (0, 5, 10, 15, 20, 25)],
             [(t, str(t)) for t in (0, 50, 100)], "years", "number")
    c.path([f(0.01 * i, p[0]) for i, p in enumerate(run) if i % 5 == 0], color=PREY, width=1.3)
    c.path([f(0.01 * i, p[1]) for i, p in enumerate(run) if i % 5 == 0], color=HUNTER, width=1.3, dash="dashed")
    words(c, *f(11.6, 90), "hares", color=PREY, pos="right")
    words(c, *f(12.1, 63), "lynx", color=HUNTER, pos="right")
    g = axes(c, (0, 110), (0, 40), (3.55, 0.45, 5.02, 1.75), [(t, str(t)) for t in (0, 50, 100)],
             [(t, str(t)) for t in (0, 20, 40)], "hares per km$^2$", "lynx per 100 km$^2$")
    loop = run[:round(TURN / 0.01)]
    c.path([g(*p) for p in loop[::5]], closed=True, color="ink", width=1.4)
    heads(c, g, loop, (0.08, 0.3, 0.62, 0.9), color="ink", width=1.4)
    c.point(g(50, 20), r=2.2)
    c.point(g(100, 20), r=1.8, color="ink")
    words(c, *g(50, 16), "rest")
