"""F12, Chapter 5, fig:f12-05-pot-section. A moist pot with a hole and a flooded pot without one. The crumbs are drawn far too large."""

from _f12_05 import CLAY, EARTH, POT_DARK, STEM, WATER, basil, cut_pot, drop, head, lead, roots, say, soil, tint, w

from bhb.figlib import figure

W, H = w(1), 3.55
Y, HIGH, BASE, TOP = 0.34, 1.32, 1.20, 1.56
FLOOD = tint(WATER, 0.45)


@figure("f12-05-pot-section", size=(W, H), aspect="equal",
        alt="Two flower pots cut open. Left, moist: crumbs of soil with a thin blue coat of water, white gaps of air between them, pale branched roots, and a hole from which drops fall into a saucer. The plant stands firm. Right, flooded: blue water fills the gaps, the roots are short and brown, there is no hole, and the plant hangs down.")
def draw(c):
    c.view(0, W, 0, H)
    a, b = 1.05, W - 1.05
    rim = Y + HIGH
    level = rim - 0.10
    top = BASE + (TOP - BASE) * (level - Y - 0.06) / (HIGH - 0.06)
    # moist
    soil(c, a, Y + 0.06, BASE, top, level - Y - 0.06, 3)
    roots(c, a, level - 0.02, 1.16, 1.06, 3, n=6, width=3.0)
    cut_pot(c, a, Y, TOP, BASE, HIGH, wall=0.07, fill=None)
    c.polygon([(a - 0.72, 0.04), (a + 0.72, 0.04), (a + 0.84, 0.20), (a + 0.77, 0.20), (a + 0.68, 0.10), (a - 0.68, 0.10), (a - 0.77, 0.20), (a - 0.84, 0.20)], fill=POT_DARK, color="ink", width=0.8)
    c.polygon([(a - 0.68, 0.10), (a + 0.68, 0.10), (a + 0.715, 0.14), (a - 0.715, 0.14)], fill=FLOOD, color=None)
    for x, y in ((-0.02, 0.375), (0.03, 0.245)):
        drop(c, a + x, y, 0.062)
    basil(c, [(a, level - 0.06), (a - 0.02, level + 0.6), (a - 0.05, level + 1.10), (a - 0.08, level + 1.48)], s=0.46, pairs=4, start=0.30)
    # flooded
    soil(c, b, Y + 0.06, BASE, top + 0.03, level + 0.04 - Y - 0.06, 3, coat=0.0, water=FLOOD)
    roots(c, b, level - 0.02, 0.80, 0.62, 4, n=5, color=tint(EARTH, 0.05), width=2.2, edge=None)
    cut_pot(c, b, Y, TOP, BASE, HIGH, wall=0.07, hole=False, fill=None)
    basil(c, [(b, level - 0.06), (b + 0.02, level + 0.5), (b + 0.14, level + 0.88), (b + 0.40, level + 0.98), (b + 0.60, level + 0.80)], s=0.46, pairs=4, start=0.42, hang=True)
    head(c, a - 0.98, H - 0.14, "moist", pos="right")
    head(c, b - 0.98, H - 0.14, "flooded", pos="right")
    m = W / 2
    say(c, m, 1.62, "water")
    lead(c, (m - 0.24, 1.60), (a + 0.735, 1.49))
    lead(c, (m + 0.24, 1.60), (b - 0.775, 1.43))
    say(c, m, 1.10, "air")
    lead(c, (m - 0.16, 1.08), (a + 0.68, 1.29))
    say(c, m, 0.58, "root")
    lead(c, (m - 0.20, 0.58), (a + 0.33, 0.86))
    lead(c, (m + 0.20, 0.58), (b - 0.32, 1.27))
