"""M2, Chapter 2, fig:m2-02-up-and-down (section 1). The cost of the old bonds and the gain of the new ones, to one scale."""

from _m2_02 import head, inch, lines, say, w
from bhb.figlib import figure

W, H = w(1), 3.35
K = 1.95 / 1856  # inches for one kilojoule


@figure("m2-02-up-and-down", size=(W, H), aspect="equal",
        alt="Two diagrams of energy, drawn to one scale. Left, hydrogen and oxygen: an arrow climbs 1,370 kilojoules to the free atoms, and a longer arrow falls 1,856 "
            "to water, which lies 486 below the start. Right, ATP and water: an arrow climbs about 800 kilojoules, and another falls by nearly the same amount to "
            "ADP and phosphate, which lie 20 below the start, a small step.")
def up_and_down(c):
    c.view(0, W, 0, H)
    inch(c)
    top = 2.72

    def level(x0, x1, y, color="ink"):
        c.path([(x0, y), (x1, y)], color=color, width=2.0)

    # hydrogen and oxygen
    y0, y1 = top - 1370 * K, top - 1856 * K
    head(c, 1.22, H - 0.14, "hydrogen burns")
    level(0.62, 1.82, top)
    say(c, 1.22, top + 0.14, "atoms, all apart")
    level(0.12, 0.92, y0)
    level(1.52, 2.32, y1)
    c.label((0.52, y0 - 0.05), r"2\,\mathrm{H_{2}} + \mathrm{O_{2}}", pos="below", gap=0)
    c.label((1.92, y1 - 0.05), r"2\,\mathrm{H_{2}O}", pos="below", gap=0)
    c.arrow((0.77, y0 + 0.03), (0.77, top - 0.03), color="muted", width=1.8)
    c.arrow((1.67, top - 0.03), (1.67, y1 + 0.03), color="accent", width=1.8)
    say(c, 0.71, (y0 + top) / 2, "1,370", pos="left", gap=0)
    say(c, 1.75, (y0 + top) / 2, "1,856", pos="right", gap=0, color="accent")
    c.path([(0.96, y0), (1.52, y0)], color="muted", width=0.7, dash="dashed")
    c.arrow((1.38, y0 - 0.01), (1.38, y1 + 0.0), color="accent", width=1.2)
    say(c, 1.32, (y0 + y1) / 2, "486", pos="left", gap=0, color="accent")

    c.path([(2.62, 0.2), (2.62, H - 0.1)], color="light", width=0.8)

    # ATP and water, on the same scale; the starts stand at one height
    x = 2.98
    z0, z1, zt = y0, y0 - 20 * K, y0 + 800 * K
    head(c, x + 0.98, H - 0.14, "ATP meets water")
    level(x + 0.38, x + 1.58, zt)
    lines(c, (x + 0.98, zt + 0.05), "the two old bonds|are apart", pos="above", gap=0)
    level(x - 0.12, x + 0.68, z0)
    level(x + 1.28, x + 2.08, z1)
    c.label((x + 0.28, z0 - 0.05), r"\mathrm{ATP} + \mathrm{H_{2}O}", pos="below", gap=0)
    c.label((x + 1.68, z1 - 0.05), r"\mathrm{ADP} + \mathrm{P_{i}}", pos="below", gap=0)
    c.arrow((x + 0.53, z0 + 0.03), (x + 0.53, zt - 0.03), color="muted", width=1.8)
    c.arrow((x + 1.43, zt - 0.03), (x + 1.43, z1 + 0.03), color="accent", width=1.8)
    say(c, x + 0.47, (z0 + zt) / 2, "about 800", pos="left", gap=0)
    say(c, x + 1.51, (z0 + zt) / 2, "about 820", pos="right", gap=0, color="accent")
    c.path([(x + 0.72, z0), (x + 1.28, z0)], color="muted", width=0.7, dash="dashed")
    say(c, x + 0.98, z0 - 0.55, "the step down is 20", color="accent")
    c.path([(x + 0.98, z0 - 0.42), (x + 1.12, z0 - 0.04)], color="ink", width=0.6)
    say(c, x + 0.98, 0.45, "all in kJ/mol, one scale")
