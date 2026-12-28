"""E1, Chapter 15, fig:e1-15-fig-cycle-strip (04-figs-and-fig-wasps.md). The shared life of a fig and its wasp in the four
steps of mech:e1-15-fig-cycle. Our own drawing; the wasps are much too large."""

from _e1_15 import BELLY, CODE, LEAF, SKIN, cut_fig, wasp, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:e1-15-fig-cycle

W, H = 2.55, 1.6
X, Y, S = 0.85, 0.64, 0.6
SET = "lslslslslslslslsl"


@figure("e1-15-fig-cycle-strip", size=(w(1), 3.55), panels=PANELS, cols=2,
        alt="Four panels with a fig cut in half. A winged wasp at the opening; the wasp inside on the flowers with pollen; small"
            " wasps among flowers with larvae and seeds; a winged wasp with pollen leaves by a hole.")
def fig_cycle(a, b, d, e):
    for c in (a, b, d, e):
        c.view(0, W, 0, H)
    cut_fig(a, X, Y, S)
    wasp(a, X + 0.09, Y + 0.76, 0.27, angle=-122)
    a.text((1.2, 1.42), "\\strut wasp with pollen", pos="right")
    a.text((1.45, 0.55), "\\strut flowers", pos="right")
    a.segment((1.46, 0.56), (1.2, 0.62), color="muted", width=0.6)
    a.caption = "a wasp enters"
    cut_fig(b, X, Y, S)
    wasp(b, X + 0.02, Y - 0.17, 0.34, angle=-8, wings=False)
    for p in ((-0.3, 0.02), (-0.24, 0.16), (0.26, 0.12), (0.3, -0.03), (-0.14, -0.32), (0.06, -0.36), (0.24, -0.2), (-0.28, -0.16)):
        b.circle((X + p[0], Y + p[1]), 0.021, color=None, fill=tint(BELLY, 0.1), n=10)
    b.text((1.45, 0.62), "\\strut pollen", pos="right")
    b.segment((1.46, 0.61), (1.185, 0.61), color="muted", width=0.6)
    b.caption = "pollen and eggs"
    cut_fig(d, X, Y, S, heads=SET)
    wasp(d, X - 0.12, Y + 0.06, 0.24, angle=10, wings=True, pollen=False)
    wasp(d, X + 0.14, Y - 0.08, 0.2, angle=-10, mirror=True, wings=False, pollen=False)
    d.circle((1.55, 0.92), 0.05, color="ink", width=0.5, fill="ink", n=16)
    d.text((1.62, 0.92), "\\strut larva", pos="right")
    d.circle((1.55, 0.62), 0.043, color="ink", width=1.0, fill="white", n=16)
    d.text((1.62, 0.62), "\\strut seed", pos="right")
    d.caption = "the young mate inside"
    cut_fig(e, X, Y, S, colour=SKIN, heads="lslsssssssssssslsl", hole=(2, 3))
    wasp(e, 1.72, Y + 0.42, 0.32, angle=20)
    e.path([(1.31, Y + 0.23), (1.47, Y + 0.31)], color="ink", width=1.0, arrow="->")
    e.text((1.45, 0.5), "\\strut ripe fig", pos="right")
    e.caption = "females leave with pollen"
