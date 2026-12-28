"""A1, Chapter 12, fig:a1-12-tree (section 7). Six groups on a tree with one firm and one weak join, and two old signs beside them."""

from _a1_02 import beetle, fish, snail  # noqa: F401
from _a1_12 import CODE, LINE, acorn_worm, lines, say, starfish, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.55
TOP, STEP, TIP = 2.72, 0.44, 1.5
NAMES = [["starfish and", "sea urchins"], ["acorn worms"], ["animals with", "a backbone"], ["\\textit{Priapulus}"], ["lamp shells"], ["snails and", "ringed worms"]]
MOUTH = [["new"], ["new"], ["new"], ["new"], ["new in some,", "first in others"], ["often first"]]
SLITS = [False, True, True, False, False, False]


@figure("a1-12-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with six tips. Starfish with sea urchins and acorn worms share a fork; Priapulus, lamp shells, and snails with ringed worms share another. These two"
            " branches and the animals with a backbone meet at one upright line with a question mark. A dashed line joins the backbone branch to the first pair. Columns give"
            " where the mouth forms and which groups have gill slits.")
def tree(c):
    c.view(0, W, 0, H)
    y = [TOP - STEP * k for k in range(6)]
    ink = {"color": "ink", "width": 1.3}
    s, u, q = 1.02, 0.38, 0.14
    top = (y[0] + y[1]) / 2
    low = (y[3] + (y[4] + y[5]) / 2) / 2
    c.path([(TIP, y[0]), (s, y[0]), (s, y[1]), (TIP, y[1])], **ink)
    c.segment((s, top), (u, top), **ink)
    c.segment((u, y[2]), (TIP, y[2]), **ink)
    c.path([(TIP, y[4]), (1.22, y[4]), (1.22, y[5]), (TIP, y[5])], **ink)
    m = (y[4] + y[5]) / 2
    c.path([(TIP, y[3]), (s, y[3]), (s, m), (1.22, m)], **ink)
    c.segment((u, low), (s, low), **ink)
    c.segment((u, top), (u, low), **ink)
    c.segment((q, (top + low) / 2), (u, (top + low) / 2), **ink)
    # the usual join
    c.segment((0.66, top), (0.66, y[2]), color="accent", width=1.8, dash="densely dashed")
    say(c, 0.52, (top + y[2]) / 2 - 0.02, "\\textbf{?}", color="accent")
    for v, name, mouth, slit in zip(y, NAMES, MOUTH, SLITS, strict=True):
        lines(c, TIP + 0.08, v + LINE / 2 * (len(name) - 1), name, pos="right")
        lines(c, 3.52, v + LINE / 2 * (len(mouth) - 1), mouth, pos="center")
        say(c, 4.77, v, "yes" if slit else "none")
    for v in y[:-1]:
        c.segment((2.6, v - STEP / 2), (W - 0.08, v - STEP / 2), color="muted", width=0.3)
    lines(c, 3.52, 3.38, ["\\textbf{mouth: new,}", "\\textbf{or first opening}"])
    lines(c, 4.77, 3.38, ["\\textbf{gill}", "\\textbf{slits}"])
    c.segment((0.2, 0.12), (0.55, 0.12), **ink)
    say(c, 0.63, 0.12, "well supported", pos="right")
    c.segment((2.2, 0.12), (2.55, 0.12), color="accent", width=1.8, dash="densely dashed")
    say(c, 2.63, 0.12, "usual join, weakly supported", pos="right")
