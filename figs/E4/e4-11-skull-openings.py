"""E4, Chapter 11, fig:e4-11-skull-openings (05-holes-behind-the-eye.md). The wall behind the eye in three patterns, and a tree.

The patterns are those of Osborn (1903) as reviewed by Abel and Werneburg (2021). The tree shows the reading of Jenkins and co-workers
(2025). The skulls are sketches of a pattern and no portraits of a specimen; the small seams between the bones are left out."""

from _e4_11 import BONE, CODE, HOLE, lead, oval, say, skull, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.6


@figure("e4-11-skull-openings", size=(W, H), aspect="equal",
        alt="Three skulls from the side, all facing left, and a small tree. First, a wall closed behind the eye socket. Second, one low opening behind the socket, coloured, with a bar of bone"
            " below it. Third, two coloured openings, one above the other, with a bar of bone between them. Below, a tree: the left branch leads to the mammals, the right branch to the"
            " living reptiles and birds, with marks for a second, upper opening and for the closed skull of the turtles. At the base stands: one low opening, inferred.")
def openings(c):
    c.view(0, W, 0, H)
    s, y = 1.45, 2.62
    for x, kind in ((0.08, "closed"), (1.92, "one"), (3.76, "two")):
        skull(c, x, y, s, kind)
    for x, t in ((0.8, "closed wall"), (2.64, "one low opening"), (4.48, "two openings")):
        say(c, x, y - 0.26, t)
    say(c, 0.12, 3.47, "eye socket", pos="right")
    lead(c, (0.6, 3.38), (0.72, 3.12))
    # the tree
    base, fork = (2.3, 0.2), (2.3, 0.72)
    left, right = (0.95, 1.72), (4.35, 1.72)
    c.segment(base, fork, color="ink", width=1.3)
    c.path([fork, left], color="ink", width=1.3)
    c.path([fork, right], color="ink", width=1.3)
    on = lambda k: (fork[0] + k * (right[0] - fork[0]), fork[1] + k * (right[1] - fork[1]))  # noqa: E731
    p = on(0.62)
    turtle = (p[0] - 0.42, 1.72)
    c.path([p, turtle], color="ink", width=1.3)
    say(c, 0.95, 1.9, "mammals")
    say(c, turtle[0] - 0.05, 1.9, "turtles")
    say(c, 4.42, 1.9, "other reptiles, birds")
    c.circle((2.3, 0.45), 0.075, fill=HOLE, color="ink", width=0.8)
    say(c, 2.46, 0.36, "one low opening, inferred", pos="right")
    m = on(0.36)
    c.circle(m, 0.075, fill=HOLE, color="ink", width=0.8)
    say(c, m[0] + 0.17, m[1] - 0.09, "upper opening added", pos="right")
    k = 0.55
    t = (p[0] + k * (turtle[0] - p[0]), p[1] + k * (turtle[1] - p[1]))
    c.circle(t, 0.075, fill=BONE, color="ink", width=0.8)
    say(c, t[0] - 0.15, t[1] + 0.02, "closed again", pos="left")
