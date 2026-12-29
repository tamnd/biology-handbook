"""L1, Chapter 13, fig:l1-13-summary (summary.md). The number of species in a forest as a balance of kinds that come and kinds that are lost."""

from _l1_13 import CODE, GREEN, lines, tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75


@figure("l1-13-summary", size=(W, H), aspect="equal",
        alt="In the middle a box with five trees of five shapes, titled the kinds in one forest. An arrow titled kinds come leads into it from the left, and an arrow titled kinds are lost leads out of it to the right. Under the left arrow stand"
            " new species, seeds from outside, warmth and rain, a long time, and a dashed arrow with a plus sign goes from them to it. Under the right arrow stand large area, many places, enemies near the parent, and a dashed arrow with a minus sign goes from them to it.")
def summary(c):
    c.view(0, W, 0, H)
    x0, x1, y0, y1 = 1.62, 3.68, 1.18, 2.42
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(GREEN, 0.92), color="ink", width=1.0)
    c.segment((x0, y0 + 0.12), (x1, y0 + 0.12), color="ink", width=0.7)
    for kind, x, s in (("umbrella", 1.98, 0.8), ("tiers", 2.4, 0.98), ("palm", 2.7, 0.66), ("buttress", 3.05, 1.0), ("cone", 3.45, 0.74)):
        tree(c, kind, x, y0 + 0.12, s)
    c.text(((x0 + x1) / 2, 2.58), "\\strut the kinds in one forest")
    lines(c, (x0 + x1) / 2, 0.95, ["who dies and who follows", "is in part a matter of luck"], color="mutedtext", step=0.18)
    for a, b, words, m in ((0.1, 1.56, "kinds come", 0.8), (3.74, 5.2, "kinds are lost", 4.47)):
        c.path([(a, 1.95), (b, 1.95)], color="accent", width=2.6, arrow="->")
        c.text((m, 2.15), "\\strut " + words, color="accent")
        c.path([(m, 1.28), (m, 1.84)], color="ink", width=1.0, dash="dashed", arrow="->")
    c.text((0.98, 1.55), "$+$")
    c.text((4.65, 1.55), "$-$")
    lines(c, 0.8, 1.1, ["new species", "seeds from outside", "warmth and rain", "a long time"], step=0.2)
    lines(c, 4.47, 1.1, ["large area", "many places", "enemies near", "the parent"], step=0.2)
