"""F6, Chapter 12, fig:f6-12-glider (02-gliders-on-the-grid.md). The neighbours of each square, and five steps of a glider."""

from _f6_12 import GLIDER, LIVE, fate, near, say, square, step, w, world
from bhb.figlib import figure

W, H = w(1), 3.42


@figure("f6-12-glider", size=(W, H), aspect="equal",
        alt="Above, a world with the number of living neighbours in each square, dots on the five squares that "
            "are alive next, and an arrow to the next world. Below, the worlds at steps 0 to 4. At step 4 the "
            "first shape is back, one square lower and one to the right.")
def glider(c):
    c.view(0, W, 0, H)
    s, x0, y0 = 0.31, 0.42, 1.66
    rows = [t[:5] for t in GLIDER[:5]]
    after = step(rows)
    for r, text in enumerate(rows):
        for k, ch in enumerate(text):
            x, y = x0 + k * s, y0 + (4 - r) * s
            square(c, x, y, s, fill=LIVE if ch == "#" else "white")
            say(c, x + s / 2, y + s / 2 - 0.005, str(near(rows, r, k)), color="white" if ch == "#" else "ink")
            if fate(ch == "#", near(rows, r, k)):
                c.circle((x + 0.045, y + s - 0.045), 0.032, n=16, fill="accent", color="white", width=0.4)
    c.polygon([(x0, y0), (x0 + 5 * s, y0), (x0 + 5 * s, y0 + 5 * s), (x0, y0 + 5 * s)], color="ink", width=1.0)
    c.arrow((x0 + 5 * s + 0.24, y0 + 2.5 * s), (x0 + 5 * s + 1.02, y0 + 2.5 * s), width=1.6)
    say(c, x0 + 5 * s + 0.61, y0 + 2.5 * s + 0.19, "one step")
    world(c, 3.32, y0, after, s)
    t, g = 0.155, (W - 0.06 - 30 * 0.155) / 4
    now = GLIDER
    for k in range(5):
        x = 0.03 + k * (6 * t + g)
        world(c, x, 0.36, now, t)
        say(c, x + 3 * t, 0.18, "step~" + str(k))
        now = step(now)
