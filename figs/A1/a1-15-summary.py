"""A1, Chapter 15, fig:a1-15-summary (summary.md). The chapter on one page: partners, parasites, colonies and two lives."""

from _a1_15 import CODE, GUEST, MUD, boxes, clam, crab_below, cypris, greenworm, lines, rect, say, sea, sun, trochophore, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55


@figure("a1-15-summary", size=(W, H), aspect="equal",
        alt="Four fields. Partners: a green worm under a sun; the algae feed the worm and get nitrogen. Parasites: a crab with a sac and a small larva; the larva shows the branch. Colonies: a"
            " twig of joined boxes with tentacles; one egg, one tissue, many members. Two lives: a larva with belts of hairs under the wavy surface of the sea and a clam in the mud; it spreads and eats,"
            " many are lost.")
def summary(c):
    c.view(0, W, 0, H)
    m, h = 2.62, 1.8
    c.segment((m, 0.06), (m, H - 0.06), color="muted", width=0.8)
    c.segment((0.04, h), (W - 0.04, h), color="muted", width=0.8)
    for x, y, t in ((0.05, H - 0.14, "Partners"), (m + 0.13, H - 0.14, "Parasites"), (0.05, h - 0.17, "Colonies"), (m + 0.13, h - 0.17, "Two lives")):
        say(c, x, y, "\\textbf{" + t + "}", pos="right")
    # partners
    sun(c, 1.32, 3.18, 0.09)
    greenworm(c, 1.32, 2.72, 1.55, dots=150, wide=0.24, r=0.013)
    lines(c, 1.32, 2.31, ["algae feed the worm,", "the worm feeds algae"])
    # parasites
    crab_below(c, 3.42, 2.68, 0.68, roots=True, width=0.7)
    cypris(c, 4.66, 2.80, 0.52, fill=tint(GUEST, 0.65), mirror=True)
    c.path([(4.32, 2.76), (4.06, 2.72)], color="ink", width=1.2, arrow="->")
    lines(c, 3.92, 2.10, ["the larva shows the branch"])
    # colonies
    boxes(c, 0.62, 0.20, 3, 0.20, 0.33, up={(-1, 2), (1, 1), (-1, 0)}, reach=0.20, width=0.7)
    lines(c, 1.24, 1.02, ["from one egg,", "joined by tissue,", "many members"], pos="right")
    # two lives
    trochophore(c, 3.20, 0.92, 0.42, gut=False, belts=2, width=0.8, hair=0.8)
    sea(c, m + 0.12, 3.78, 1.36, waves=5, color="water", width=1.4)
    rect(c, m + 0.12, 0.08, 3.78, 0.46, fill=MUD, color=None)
    clam(c, 3.20, 0.25, 0.26, siphon=0.17, width=0.7)
    lines(c, 3.92, 1.16, ["spreads, eats", "other food,", "and most", "are lost"], pos="right")
