"""G2, Chapter 1, fig:g2-01-four-groups (section 1). The four groups of mice of 1928: what went in and what came out."""

from _g2_01 import FAINT, head, inch, pair, say, w
from bhb.figlib import BACK, bio, figure

W, H = w(1), 3.56
R = 0.80


def one(c, x, y, s, dead, level):
    """A mouse with the body s long and its left end near x; a dead one lies on its back."""
    if dead:
        bio.mouse(c, at=(x + s * 2.0, y + 0.21 * s), angle=180, level=level, long=s)
    else:
        bio.mouse(c, at=(x, y - 0.24 * s), angle=0, level=level, long=s)


@figure("g2-01-four-groups", size=(W, H), aspect="equal",
        alt="Four rows. Each row shows what a group of mice received, a mouse, and what was found. Row 1: living smooth cells of type III; the mouse dies; type III is "
            "found. Row 2: heat-killed smooth cells of type III; seven of seven mice well; no smooth colonies, apart from one odd colony on one plate. Row 3: living "
            "rough cells that come from type II; mice well; no smooth colonies. Row 4: heat-killed type III together with living rough cells from type II; five of "
            "eight mice have living smooth cells of type III, and three of these five died of blood infection.")
def four_groups(c):
    inch(c, W, H)
    top = H - 0.33
    c.rounded_rect(0.0, 0.0, W, R - 0.02, 0.06, fill=FAINT, color=None, layer=BACK)
    head(c, 0.98, H - 0.14, "What went in")
    head(c, 4.36, H - 0.14, "What came out")
    rows = [((("s", 0),), ("living smooth", "type III"), True, ("the mouse dies", "living smooth III")),
            ((("s", 1),), ("heat-killed smooth", "type III"), None, ("7 of 7 mice well", "one odd smooth colony")),
            ((("r", 0),), ("living rough", "from type II"), False, ("mice well", "no smooth colonies")),
            ((("s", 1), ("r", 0)), ("both together", "dead III, living rough"), None, ("5 of 8: living smooth III", "3 of these 5 died"))]
    for k, (cells, words, dies, found) in enumerate(rows):
        y = top - R * (k + 0.5)
        c.path([(0, y + R / 2), (W, y + R / 2)], color="muted", width=0.5)
        for j, (kind, dead) in enumerate(cells):
            dy = 0 if len(cells) == 1 else (0.17, -0.19)[j]
            pair(c, 0.33, y + dy, 0.26 if len(cells) == 2 else 0.36, smooth=kind == "s", dead=bool(dead))
        say(c, 0.66, y + 0.10, words[0], "right")
        say(c, 0.66, y - 0.11, words[1], "right")
        c.arrow((2.18, y), (2.44, y), color="ink", width=1.2)
        if dies is not None:
            one(c, 2.58, y, 0.52, dies, 2)
        elif k == 1:
            for j in range(7):
                one(c, 2.55 + 0.275 * (j % 4), y + (0.15 if j < 4 else -0.17), 0.128, False, 1)
        else:
            for j in range(8):
                one(c, 2.55 + 0.275 * (j % 4), y + (0.15 if j < 4 else -0.17), 0.128, j < 3, 1)
        say(c, 3.74, y + 0.10, found[0], "right")
        say(c, 3.74, y - 0.11, found[1], "right")
