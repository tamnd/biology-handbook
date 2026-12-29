"""L1, Chapter 3, fig:l1-03-summary (summary.md). The chapter in three pictures. Drawings with no scale."""

from _l1_03 import CODE, SOIL, hill, herb, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("l1-03-summary", size=(w(1), 2.5), panels=3, cols=3, aspect="equal",
        alt="Three panels. Panel a, the band: a hill-shaped curve over an axis from little to much, with three nested bars named breeds, grows and stays alive. Panel b, the shortest supply: three "
            "bars named N, P and K, of which P is the shortest, and a dashed line at the height of P with the word growth. Panel c, the edge: a dashed line between a place with three flowers and "
            "a white space with a question mark, and below it three short lines that say cannot live, kept out, never came.")
def summary(a, b, c):
    for p in (a, b, c):
        p.view(0, 1.66, 0, 2.0)
    a.path([(0.03, 1.12), (1.64, 1.12)], color="ink", width=0.9, arrow="->")
    a.path(hill(0.10, 1.52, 1.12, 0.80), color="accent", width=1.6)
    a.text((0.0, 1.12), "\\strut little", pos="below right", gap=0, color="mutedtext", size="footnotesize")
    a.text((1.66, 1.12), "\\strut much", pos="below left", gap=0, color="mutedtext", size="footnotesize")
    for name, half, y, k in (("breeds", 0.34, 0.66, 0.38), ("grows", 0.52, 0.36, 0.58), ("stays alive", 0.71, 0.06, 0.76)):
        rect(a, 0.81 - half, y, 0.81 + half, y + 0.22, fill=tint("plastid", k), color="ink", width=0.7)
        say(a, 0.81, y + 0.11, name)
    a.caption = "the band"
    for x, h, name in ((0.27, 1.45, "N"), (0.83, 0.72, "P"), (1.39, 1.15, "K")):
        rect(b, x - 0.16, 0.26, x + 0.16, 0.26 + h, fill="accent" if name == "P" else tint("ink", 0.75), color="ink", width=0.8)
        say(b, x, 0.13, name)
    b.segment((0.06, 0.26), (1.60, 0.26), color="ink", width=0.9)
    b.segment((0.06, 0.98), (1.60, 0.98), color="ink", width=1.0, dash="dashed")
    say(b, 0.83, 1.11, "growth")
    b.caption = "the shortest supply"
    c.polygon([(0.02, 1.02), (0.84, 1.02), (0.84, 1.16), (0.02, 1.16)], fill=SOIL, color=None)
    c.segment((0.02, 1.16), (1.64, 1.16), color="ink", width=0.8)
    c.segment((0.84, 0.92), (0.84, 1.95), color="ink", width=1.0, dash="dashed")
    for x in (0.17, 0.43, 0.68):
        herb(c, x, 1.16, 0.46)
    c.text((1.25, 1.52), "?", pos="center", size="Large")
    for k, one in enumerate(("cannot live", "kept out", "never came")):
        say(c, 0.83, 0.68 - 0.25 * k, one)
    c.caption = "the edge"
