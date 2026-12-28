"""F12, Chapter 4, fig:f12-04-way (04-the-way-of-a-mouthful.md). The gut on a map of the body. Times: the usual ranges of a capsule in 1,885 healthy
volunteers (Nandhra and co-workers 2023): stomach 2.4 to 3.5 h, small intestine 3.3 to 5.7 h, large intestine 15.9 to 28.9 h, whole way 23.0 to 37.4 h."""

from _f12_04 import body, gut, head, lead, put, say, w

from bhb.figlib import figure

W, H = w(0.9), 3.55


@figure("f12-04-way", size=(W, H), aspect="equal",
        alt="A body from the front with the gut inside. Labels: mouth, food pipe, liver, pancreas, stomach 2 to 4 hours, small intestine 3 to 6 hours, large intestine 16 to 29 hours, the whole way 23 to 37 hours.")
def draw(c):
    c.view(0, W, 0, H)
    x, y, s = 2.36, 0.33, 2.08
    q = put(x, y, s)

    def at(u, v):
        return tuple(q([(u, v)])[0])
    body(c, q)
    gut(c, q, s)
    left, right = 1.18, 3.56
    say(c, left, 2.92, "mouth", pos="left", gap=0)
    lead(c, (left + 0.05, 2.92), at(-0.045, 1.205))
    say(c, left, 2.44, "food pipe", pos="left", gap=0)
    lead(c, (left + 0.05, 2.44), at(-0.015, 0.94))
    say(c, left, 1.78, "liver", pos="left", gap=0)
    lead(c, (left + 0.05, 1.78), at(-0.18, 0.67))
    say(c, left, 1.10, "pancreas", pos="left", gap=0)
    lead(c, (left + 0.05, 1.12), at(-0.05, 0.425))
    head(c, right, 2.22, "stomach", pos="right")
    say(c, right, 2.02, "2 to 4 hours", pos="right")
    lead(c, (right + 0.02, 2.12), at(0.15, 0.68))
    head(c, right, 1.42, "small intestine", pos="right")
    say(c, right, 1.22, "3 to 6 hours", pos="right")
    lead(c, (right + 0.02, 1.32), at(0.10, 0.27))
    head(c, right, 0.72, "large intestine", pos="right")
    say(c, right, 0.52, "16 to 29 hours", pos="right")
    lead(c, (right + 0.02, 0.62), at(0.21, 0.20))
    head(c, 0.04, 0.42, "the whole way", pos="right")
    say(c, 0.04, 0.22, "23 to 37 hours", pos="right")
