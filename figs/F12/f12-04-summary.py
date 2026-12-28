"""F12, Chapter 4, fig:f12-04-summary (summary.md). One bowl of rice, one body and three ways out."""

from _f12_04 import GREEN, GUT, SLATE, STARCH, WATER, arrow, beads, body, bowl, gut, lead, line, microbe, put, rect, say, scissors, tint, w

from bhb.figlib import figure

W, H = w(1), 3.4


@figure("f12-04-summary", size=(W, H), aspect="equal",
        alt="A body with the gut in the middle and a bowl of rice at the left. Beside the body: scissors that cut a string, beads that pass the wall, and microbes on a fibre. Three arrows go out: a wide one, breath, and two thin ones, water and solid.")
def draw(c):
    c.view(0, W, 0, H)
    x, y, s = 2.66, 0.36, 1.86
    q = put(x, y, s)

    def at(u, v):
        return tuple(q([(u, v)])[0])
    body(c, q)
    gut(c, q, s)
    # in: the rice
    bowl(c, 0.56, 2.50, 0.72, 4)
    say(c, 0.56, 2.32, "rice")
    line(c, (1.02, 2.86), (1.70, 2.98), at(-0.075, 1.205), width=1.8, arrow="->")
    # beside: the cut and the wall
    beads(c, [(0.20 + 0.18 * i, 1.66) for i in range(7)], 0.075, cut=(3,))
    scissors(c, 0.83, 1.42, 0.42, 90, 20)
    say(c, 0.06, 1.90, "cut", pos="right", gap=0)
    lead(c, (1.40, 1.66), at(-0.02, 0.44))
    for k in range(4):
        rect(c, 0.12 + 0.31 * k, 0.42, 0.43 + 0.31 * k, 0.68, GUT, "ink", 0.8)
    rect(c, 0.12, 0.10, 1.36, 0.28, tint("#B03A2E", 0.65), "ink", 0.7)
    for u, v in ((0.28, 0.84), (0.58, 0.80), (0.92, 0.86), (1.22, 0.80), (0.74, 0.19), (1.12, 0.19), (0.34, 0.19)):
        c.circle((u, v), 0.062, fill=STARCH, color="ink", width=0.8)
    c.path([(0.74, 0.90), (0.74, 0.30)], color="ink", width=1.5, arrow="->")
    say(c, 0.06, 1.03, "into the blood", pos="right", gap=0)
    lead(c, (1.36, 0.60), at(-0.07, 0.24))
    # out
    arrow(c, 3.10, 4.22, 2.62, 0.44, tint(SLATE, 0.25))
    say(c, 4.30, 2.62, "breath", pos="right", gap=0)
    arrow(c, 3.62, 4.22, 1.84, 0.13, WATER)
    say(c, 4.30, 1.84, "water", pos="right", gap=0)
    # the guests
    fibre = [(3.92 + 0.15 * i, 1.12 + 0.03 * (-1) ** i) for i in range(8)]
    for a, b in zip(fibre, fibre[1:]):
        c.path([a, b], color=tint(GREEN, 0.0), width=2.2)
    for p in fibre:
        c.circle(p, 0.055, fill=STARCH, color="ink", width=0.7)
    for a, b, t in ((4.04, 1.30, 15), (4.42, 1.28, -20), (4.86, 1.32, 10), (4.62, 0.95, 5)):
        microbe(c, a, b, 0.24, t, tint(GREEN, 0.50))
    say(c, 3.92, 0.72, "microbes, fibre", pos="right", gap=0)
    lead(c, (3.86, 1.08), at(0.225, 0.26))
    c.path([(x, y - 0.03), (x, 0.10)], color="ink", width=1.8, arrow="->")
    say(c, x + 0.76, 0.16, "solid", pos="right", gap=0)
    lead(c, (x + 0.72, 0.16), (x + 0.07, 0.17))
