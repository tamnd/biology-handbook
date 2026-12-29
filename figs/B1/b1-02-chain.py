"""B1, Chapter 2, fig:b1-02-chain (section 4). Four links on a daisy, after Smith and Townsend 1907."""

from _b1_02 import colonies, daisy, dish, heap, lens, rod, say, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 2.62


def view_of_rods(c, p, x, y, r, seed):
    lens(c, p, x, y, r)
    for m, t in heap(9, r * 0.92, 0.15, 0.052, seed, gap=1.6):
        rod(c, x + m[0], y + m[1], 0.15, 0.052, t)


@figure("b1-02-chain", size=(W, H), aspect="equal", panels=PANELS, cols=4, ratios=(1.16, 0.86, 1.62, 1.16),
        alt="Four panels with a daisy plant. a: a daisy with a pale lump on its stem, and a round view of small rods from the lump. b: a round dish with colonies "
            "that are all alike. c: two healthy daisies side by side; the first has been pricked with bacteria and has a lump, the second has been pricked with a "
            "clean needle and has none. d: a round view of the new lump with the same small rods.")
def strip(a, b, d, e):
    s = 1.55
    for c, wide, seed in ((a, 1.16, 3), (e, 1.16, 8)):
        c.view(0, wide, -0.42, 1.72)
        daisy(c, 0.36, 0.0, s, lump=True)
        view_of_rods(c, (0.36 + 0.115 * s, 0.41 * s), 0.86, 0.98, 0.29, seed)
    b.view(0, 0.86, -0.42, 1.72)
    dish(b, 0.43, 0.75, 0.42)
    colonies(b, 0.43, 0.75, [(-0.20, 0.20), (0.02, 0.27), (0.22, 0.14), (-0.28, -0.02), (-0.03, 0.05), (0.25, -0.10), (-0.16, -0.22), (0.07, -0.18)], 0.045)
    d.view(0, 1.62, -0.42, 1.72)
    daisy(d, 0.40, 0.0, s, lump=True)
    daisy(d, 1.22, 0.0, s, prick=True)
    say(d, 0.40, -0.13, "with")
    say(d, 0.40, -0.31, "bacteria")
    say(d, 1.22, -0.13, "clean")
    say(d, 1.22, -0.31, "needle")
    a.caption = "find"
    b.caption = "separate"
    d.caption = "cause it again"
    e.caption = "find again"
