"""M1, Chapter 3, fig:m1-03-insulin-chains. Every residue and every bridge of the insulin of cattle."""

from _m1_03 import A_CHAIN, B_CHAIN, CODE, EDGE, FILL, KIND, chain, inch, say  # noqa: F401
from bhb.figlib import figure

STEP = 0.176


@figure(
    "m1-03-insulin-chains",
    size=(5.29, 2.75),
    alt=(
        "The two chains of cattle insulin as rows of beads with one letter each. The A chain above has 21 "
        "beads, GIVEQCCASVCSLYQLENYCN. The B chain below has 30 beads, FVNQHLCGSHLVEALYLVCGERGFFYTPKA. Lines "
        "join A7 to B7 and A20 to B19, and an arch over the A chain joins A6 to A11. Oily residues, polar "
        "residues, positive ones with a plus sign and negative ones with a minus sign have different fills. A "
        "frame marks the residues A8 to A10 and B30, where the insulins of pig, sheep, cattle and people "
        "differ."
    ))
def insulin_chains(c):
    inch(c)
    ya, yb = 1.45, 0.75
    a = chain(c, 0, ya, A_CHAIN, STEP, 0.083, fill=[FILL[KIND[k]] for k in A_CHAIN])
    b = chain(c, 0, yb, B_CHAIN, STEP, 0.083, fill=[FILL[KIND[k]] for k in B_CHAIN])
    for row, letters in ((a, A_CHAIN), (b, B_CHAIN)):
        for (x, y), one in zip(row, letters, strict=True):
            mark = {"plus": "+", "minus": "-"}.get(KIND[one])
            if mark:
                c.label((x, y - 0.17), mark, pos="center")
    for p, q in ((a[6], b[6]), (a[19], b[18])):
        u = [p[0], p[1] - 0.09], [q[0], q[1] + 0.09]
        c.segment(*u, width=2.2)
    x0, x1 = a[5][0], a[10][0]
    c.polyline([(x0, ya + 0.09), (x0, ya + 0.36), (x1, ya + 0.36), (x1, ya + 0.09)], width=2.2)
    c.rounded_rect(a[7][0] - 0.1, ya - 0.115, a[9][0] + 0.1, ya + 0.115, 0.03, color="ink", width=1.3, dash="densely dashed")
    c.rounded_rect(b[29][0] - 0.11, yb - 0.115, b[29][0] + 0.11, yb + 0.115, 0.03, color="ink", width=1.3, dash="densely dashed")
    for k in (1, 6, 7, 11, 20, 21):
        dx = {6: -0.09, 7: 0.0, 11: 0.1, 20: -0.02, 21: 0.04}.get(k, 0)
        c.text((a[k - 1][0] + dx, ya + 0.1), f"${k}$", pos="above", color="muted", gap=1)
    for k in (1, 7, 19, 30):
        c.text((b[k - 1][0], yb - 0.11), f"${k}$", pos="below", color="muted", gap=1)
    say(c, -0.09, ya + 0.45, "A chain", pos="right", gap=0)
    say(c, -0.09, yb - 0.42, "B chain", pos="right", gap=0)
    x = 0.0
    for kind, words in (("oily", "oily"), ("polar", "polar"), ("plus", "positive"), ("minus", "negative"), ("none", "glycine")):
        c.circle((x, 0.0), 0.075, fill=FILL[kind], color="ink", width=0.8)
        if kind in ("plus", "minus"):
            c.label((x, 0.0), "+" if kind == "plus" else "-", pos="center")
        say(c, x + 0.11, 0.0, words, pos="right", gap=0)
        x += 1.05
