"""F12, Chapter 8, fig:f12-08-grass-and-mower (04-why-grass-survives-the-mower.md). A grass plant and a sunflower before and after a cut."""

from _f12_08 import LEAF, LEAF2, RED, SOIL, STEM, curve, grass, leaf, rect, say, stroke, w
from bhb.figlib import figure

W, H = w(1), 3.40
PW = (W - 0.12) / 2
G, CUT = 0.86, 1.40


def sunflower(c, x, y, cut=False):
    top = y + (CUT - G if cut else 1.42)
    stroke(c, curve([(x, y), (x + 0.02, y + 0.6), (x, y + 1.42)] if not cut else [(x, y), (x + 0.01, y + 0.3), (x + 0.01, top)], 25), STEM, 4.0)
    for k, (v, s) in enumerate(((0.20, 0.44), (0.62, 0.50), (0.98, 0.42), (1.26, 0.28))):
        if cut and k:
            break
        for m in (1, -1):
            leaf(c, (x + m * 0.02, y + v + (0.06 if m > 0 else 0)), 90 - m * (58 - 5 * k), s, LEAF if k % 2 else LEAF2, width=0.7)
    if cut:
        c.path([(x - 0.035, top), (x + 0.055, top)], color="ink", width=1.4)
        return
    for a in (55, 125, 78, 102):
        leaf(c, (x, y + 1.40), a, 0.22, LEAF, width=0.7)
    c.circle((x, y + 1.46), 0.062, fill=RED, color="white", width=0.8)


@figure("f12-08-grass-and-mower", size=(W, H), aspect="equal",
        alt="Two panels, each with a dashed line at the height of the mower. Panel a, before the cut: a grass plant has a red dot close to the soil, below the line, and a young sunflower has "
            "a red dot at the top of its stem, above the line. Panel b, after the cut: the grass has flat ends and keeps its red dot. The sunflower is a bare stem with two low leaves and no red dot.")
def grass_and_mower(c):
    c.view(0, W, 0, H)
    for k, words in enumerate(("before the cut", "after the cut")):
        x0 = k * (PW + 0.12)
        x1 = x0 + PW
        c.text((x0 + 0.04, H - 0.14), "({})~{}".format("ab"[k], words), pos="right")
        rect(c, x0, G - 0.20, x1, G, SOIL)
        grass(c, x0 + 0.70, G, 1.45, 0.95, CUT if k else None, thick=0.075)
        sunflower(c, x0 + 1.90, G, bool(k))
        c.path([(x0, CUT), (x1, CUT)], color="ink", width=1.2, dash="dashed")
        say(c, x0 + 0.70, 0.52, "grass")
        say(c, x0 + 1.90, 0.52, "a sunflower")
    c.circle((0.62, 0.16), 0.055, fill=RED, color=None)
    say(c, 0.76, 0.16, "the growing point", pos="right")
    c.path([(2.72, 0.16), (3.10, 0.16)], color="ink", width=1.2, dash="dashed")
    say(c, 3.20, 0.16, "the height of the mower", pos="right")
