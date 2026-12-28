"""F12, Chapter 4, fig:f12-04-chapter-map (index.md). A plate and a body; each of the six numbers is a section of the chapter."""

from _f12_04 import AIR, CLAY, GRAIN, GREEN, SLATE, beads, body, closed, gut, heap, lead, leafy, line, microbe, oval, put, say, scissors, tint, w

from bhb.figlib import figure

W, H = w(1), 3.3


@figure("f12-04-chapter-map", size=(W, H), aspect="equal",
        alt="A plate at the left and a body in the middle, with six numbered labels: 1 the plate, 2 taste and smell, 3 scissors and beads, 4 the way, 5 out with the breath, 6 fibre and microbes.")
def draw(c):
    c.view(0, W, 0, H)
    x, y, s = 2.72, 0.30, 1.86
    q = put(x, y, s)
    body(c, q)
    gut(c, q, s)
    # 1 the plate
    px, py = 0.86, 2.02
    c.polygon(oval(px, py, 0.62), fill="white", color="ink", width=1.1)
    c.polygon(oval(px, py, 0.49), color=tint(SLATE, 0.4), width=0.7)
    c.polygon(closed((px - 0.42, py + 0.02), (px - 0.30, py + 0.33), (px - 0.02, py + 0.40), (px + 0.04, py + 0.12), (px - 0.12, py - 0.06), (px - 0.32, py - 0.08)), fill=GRAIN, color="ink", width=0.8)
    for a, b in ((-0.30, 0.10), (-0.20, 0.22), (-0.08, 0.30), (-0.22, 0.02), (-0.10, 0.14), (-0.33, 0.20)):
        c.path([(px + a, py + b), (px + a + 0.04, py + b + 0.02)], color=tint(SLATE, 0.3), width=1.0)
    c.polygon(closed((px + 0.08, py + 0.26), (px + 0.30, py + 0.30), (px + 0.44, py + 0.10), (px + 0.36, py - 0.08), (px + 0.14, py - 0.02)), fill=tint(CLAY, 0.55), color="ink", width=0.8)
    for a, b, t in ((-0.26, -0.22, -10), (-0.10, -0.32, 8), (-0.14, -0.18, 6)):
        leafy(c, px + a, py + b, 0.42, t, tint(GREEN, 0.38))
    say(c, px, 2.84, "1  the plate")
    line(c, (1.56, 2.18), (2.10, 2.50), (2.50, y + 1.20 * s), width=1.8, arrow="->")
    # 3 scissors and beads
    beads(c, [(0.36 + 0.17 * i, 0.84) for i in range(6)], 0.07, cut=(3,))
    scissors(c, 0.955, 0.60, 0.42, 90, 20)
    say(c, 0.80, 1.14, "3  scissors, beads")
    lead(c, (1.42, 0.90), (x - 0.10, y + 0.53 * s))
    # the right side
    r = 3.92
    say(c, r, 2.98, "2  taste and smell", pos="right", gap=0)
    lead(c, (r - 0.06, 2.96), (x + 0.10, y + 1.29 * s))
    say(c, r, 2.42, "5  out with the breath", pos="right", gap=0)
    c.polygon(closed((x + 0.22, 2.50), (x + 0.60, 2.68), (x + 1.02, 2.60), (x + 1.08, 2.44), (x + 0.86, 2.30), (x + 0.50, 2.34)), fill=AIR, color=None)
    line(c, (x + 0.14, y + 1.19 * s), (x + 0.50, 2.50), (x + 1.02, 2.46), width=1.8, arrow="->")
    say(c, r, 1.42, "4  the way", pos="right", gap=0)
    lead(c, (r - 0.06, 1.42), (x + 0.21 * s, y + 0.62 * s))
    say(c, r, 0.86, "6  fibre, microbes", pos="right", gap=0)
    lead(c, (r - 0.06, 0.86), (x + 0.222 * s, y + 0.25 * s))
    for i, (a, b, t) in enumerate(((4.10, 0.46, 20), (4.44, 0.56, -30), (4.76, 0.42, 10), (4.42, 0.30, 65))):
        microbe(c, a, b, 0.26, t, tint(GREEN, 0.40 + 0.12 * (i % 3)))
