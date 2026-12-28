"""E1, Chapter 8, fig:e1-08-summary (summary.md). The way from a claim of adaptation to its rivals and its tests."""

from _e1_08 import CODE, egg, lines, low_curve, shell, small_tree, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
RIVALS = ["by-product", "history", "constraint", "trade-off", "chance"]


def box(c, x0, y0, x1, y1, **kw):
    c.rounded_rect(x0, y0, x1, y1, 0.06, color=kw.pop("color", "ink"), width=0.9, fill=kw.pop("fill", "white"))


@figure("e1-08-summary", size=(W, H), aspect="equal",
        alt="From left to right: the claim with its trait, its effect and its comparison; five rival explanations; three"
            " tools, change the trait, compare species, measure against a prediction. Below: a test counts only if it"
            " can fail.")
def summary(c):
    c.view(0, W, 0, H)
    c.text((0.72, 2.97), "the claim", color="mutedtext")
    c.text((2.47, 2.97), "five rivals", color="mutedtext")
    c.text((4.32, 2.97), "three tools", color="mutedtext")
    box(c, 0.05, 1.12, 1.4, 2.2, color="accent", fill=tint("accent", 0.92))
    lines(c, 0.72, 1.95, ["trait"])
    lines(c, 0.72, 1.7, ["effect"])
    lines(c, 0.72, 1.45, ["compared", "with what?"])
    for k, one in enumerate(RIVALS):
        y = 2.6 - 0.47 * k
        box(c, 1.9, y - 0.16, 3.05, y + 0.16)
        c.text((2.475, y), "\\strut " + one)
    for y, icon, words in ((2.42, "egg", ["change", "the trait"]), (1.66, "tree", ["compare", "species"]),
                           (0.9, "curve", ["measure against", "a prediction"])):
        box(c, 3.5, y - 0.34, W - 0.03, y + 0.34)
        if icon == "egg":
            egg(c, 3.72, y - 0.08, 0.25, angle=10)
            shell(c, 3.9, y + 0.06, 0.25)
        elif icon == "tree":
            small_tree(c, 3.86, y - 0.2, 0.46, marks=(0, 1, 3))
        else:
            low_curve(c, 3.65, y - 0.17, 0.42)
        lines(c, 4.72, y + 0.08, words)
    c.path([(1.45, 1.66), (1.85, 1.66)], color="ink", width=1.1, arrow="->")
    c.path([(3.1, 1.66), (3.45, 1.66)], color="ink", width=1.1, arrow="->")
    c.text((W / 2, 0.16), "a test counts only if it can fail")
