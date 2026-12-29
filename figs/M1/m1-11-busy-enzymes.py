"""M1, Chapter 11, fig:m1-11-busy-enzymes (section 2). The curve that levels off, with ten enzymes at three of its points."""

from _m1_11 import Plot, law, lead, say, tiny, w
from bhb.figlib import figure

W, H = w(1), 3.5
WINDOWS = [(0.80, 0.25, (1, 8)), (2.42, 1.0, (0, 2, 5, 7, 9)), (4.50, 9.0, (0, 1, 2, 3, 4, 5, 6, 8, 9))]


@figure("m1-11-busy-enzymes", size=(W, H), aspect="equal",
        alt="A curve of the rate against the concentration of substrate. It rises steeply and then levels off below a dashed line for the maximum rate. Three "
            "points on it are joined to three windows above. Each window holds ten small plum enzymes with a notch. In the first window two notches hold a "
            "blue dot, in the second five, in the third nine.")
def busy(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.44, 0.40, 5.06, 1.86), (0, 9.6), (0, 1.08))
    f.frame([], [])
    c.path([f(0, 1), f(9.6, 1)], color="muted", width=1.0, dash="dashed")
    f.curve(lambda s: law(s, 1, 1), 0, 9.6, color="protein", width=2.0)
    for x, s, full in WINDOWS:
        share = law(s, 1, 1)
        assert round(10 * share) == len(full)
        c.rounded_rect(x - 0.74, 2.50, x + 0.74, 3.12, 0.06, fill="white", color="muted", width=0.9)
        lead(c, f(s, share), ({0.25: f(s, 0)[0], 1.0: 1.74, 9.0: x}[s], 2.50))
        c.circle(f(s, share), 0.055, fill="ink", color="ink")
        for k in range(10):
            tiny(c, x - 0.56 + 0.28 * (k % 5), 2.94 - 0.27 * (k // 5), k in full)
        say(c, x, 3.28, f"{len(full)} of 10 busy")
    say(c, 2.75, 0.18, "substrate")
    say(c, 0.10, 2.10, "rate", pos="right", gap=0)
    say(c, 3.05, f(0, 1)[1] + 0.13, "maximum rate", pos="right", gap=0)
