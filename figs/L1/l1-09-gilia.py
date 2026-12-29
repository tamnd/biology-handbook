"""L1, Chapter 9, fig:l1-09-gilia (04-eaten-and-still-alive.md). Scarlet gilia left whole and eaten, and the fruits per plant."""

from _l1_09 import CODE, dot_bar, frame, gilia, lines, w  # noqa: F401
from bhb.figlib import figure

W, H = w(0.9), 2.62
BOX = (2.86, 0.62, 4.62, 2.52)


@figure("l1-09-gilia", size=(W, H), aspect="equal",
        alt="Left: two drawings of a plant. An uneaten plant has one tall stalk with flowers. An eaten plant has a cut stump and five new stalks with flowers. Right: three dots with error bars for"
            " fruits per plant. Eaten by deer or elk 53.1, cut with scissors 48.5, left whole 21.3, with standard errors of 8.7, 8.6 and 4.6.")
def scarlet_gilia(c):
    c.view(0, W, 0.18, 0.18 + H)
    c.segment((0.08, 0.60), (2.36, 0.60), color="muted", width=1.0)
    gilia(c, 0.55, 0.60, 1.85)
    gilia(c, 1.65, 0.60, 1.85, eaten=True)
    lines(c, 0.55, 0.42, ["left whole"])
    lines(c, 1.65, 0.42, ["eaten"])
    f = frame(c, (0, 3), (0, 70), "", "fruits per plant", xticks=(), yticks=(0, 20, 40, 60), box=BOX)
    for x, mean, se, words, ink in ((0.5, 21.3, 4.6, ["left", "whole"], "ink"), (1.5, 48.5, 8.6, ["cut with", "scissors"], "ink"), (2.5, 53.1, 8.7, ["eaten"], "accent")):
        dot_bar(c, *f(x, mean), se * abs(f.ky), 0.05, ink, r=2.8)
        lines(c, f(x, 0)[0], BOX[1] - 0.16, words, color=ink)
