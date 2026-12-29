"""L1, Chapter 10, fig:l1-10-harm-to-help (section 7). Five pairs on a line from harm to help, seen from the host. A sketch."""

from _l1_10 import CODE, lines, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.3
X0, X1, MID = 1.75, 5.18, 3.40
ROWS = [
    (["Fungus", "on a root"], 4.75, 3.12, "more phosphorus in the soil"),
    (["Ants on the", "thorn tree"], 4.70, 2.35, "no large animals"),
    (["Algae of type D", "in a coral"], 2.65, 4.45, "hotter summers"),
    (["Egret beside", "the buffalo"], MID, None, ""),
    (["Fluke in", "the liver"], 2.25, None, ""),
]


@figure("l1-10-harm-to-help", size=(W, H), aspect="equal",
        alt="A line from harm to help with zero in the middle, and five rows above it. Fungus on a root: an arrow from help to a little harm, more phosphorus in the soil. Ants on the thorn tree: an arrow from help to"
            " harm, no large animals. Algae of type D in a coral: an arrow from harm to help, hotter summers. Egret beside the buffalo: a dot at zero. Fluke in the liver: a dot on the side of harm.")
def chart(c):
    c.view(0, W, 0, H)
    base = 0.36
    c.segment((MID, base - 0.06), (MID, H - 0.03), color="muted", width=0.8, dash="dashed")
    c.path([(X0, base), (X1, base)], color="ink", width=1.2, arrow="<->")
    say(c, X0 + 0.02, base - 0.19, "harm", pos="right")
    say(c, MID, base - 0.19, "no effect")
    say(c, X1 - 0.02, base - 0.19, "help", pos="left")
    for k, (name, a, b, why) in enumerate(ROWS):
        y = 2.88 - 0.56 * k
        lines(c, 0.03, y + 0.08, name, pos="right")
        c.circle((a, y), 0.06, fill="accent", color="accent", width=0.8, n=24)
        if b:
            c.path([(a + (0.09 if b > a else -0.09), y), (b, y)], color="accent", width=1.8, arrow="->")
            say(c, MID + 0.08, y + 0.17, why, pos="right", color="mutedtext")
