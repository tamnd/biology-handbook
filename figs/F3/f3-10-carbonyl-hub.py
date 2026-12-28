"""F3, Chapter 10, fig:f3-10-carbonyl-hub. The carbonyl carbon as the handle for five moves of the cell."""

from _f3_10 import carbonyl, sugar
from _f3_kit import CODE, Mol, card, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-10-carbonyl-hub",
    size=(5.02, 3.4),
    alt="A carbonyl group drawn in the centre, a carbon marked delta plus joined to an oxygen marked delta"
    " minus, labelled the handle. Five arrows point outward to five labelled branches. Up: nucleophilic"
    " addition, to a hemiacetal and an acetal, labelled this chapter, with a small sugar ring. Upper"
    " right: acyl transfer, a group leaves the carbonyl carbon, labelled Chapter 11. Lower right: enol and"
    " aldol, a carbon beside the carbonyl joins another carbon, labelled Chapter 12. Lower left: imine, a"
    " nitrogen adds and water leaves, labelled Chapter 13. Upper left: hydride adds, the carbonyl is"
    " reduced to an alcohol, labelled Chapter 14. A note reads one carbon poor in electrons is the handle"
    " for five moves of the cell.")
def carbonyl_hub(c):
    inch(c)
    c.circle((0, 0), 0.52, color="accent", fill=tint("accent", 0.9), width=1.2)
    carbonyl(c, (-0.17, 0.05), b=0.36, lone=(), spots=False)
    c.text((0, -0.62), "the handle", pos="below", gap=0, color="accent")
    W, H = 0.82, 0.38
    pull = (
        ((0, 0.55), (0, 1.02)),
        ((0.5, 0.2), (0.82, 0.36)),
        ((0.5, -0.2), (0.82, -0.36)),
        ((-0.5, -0.2), (-0.82, -0.36)),
        ((-0.5, 0.2), (-0.82, 0.36)),
    )
    spots = (
        ((0, 1.43), "hemiacetal,|acetal|(this chapter)", ""),
        ((1.68, 0.6), "acyl transfer|Chapter 11", "C1 0,0; O:O C1 90 =; C2 C1 210; X:X C1 330|X C1-X"),
        ((1.68, -0.6), "enol and aldol|Chapter 12", "C1 -0.75,0; O1:O C1 90 =; C2 C1 -30; C3 C2 30; O3:OH C3 90|C2-C3"),
        ((-1.68, -0.6), "imine|Chapter 13", "C1 0,0; N:N C1 90 =; C2 C1 210; C3 C1 330; C4 N 30|N C1=N N-C4"),
        (
            (-1.68, 0.6),
            "hydride, to|an alcohol|Chapter 14",
            "C1 0,0; O:OH C1 90; C2 C1 200; C3 C1 340; H:H C1 270|H C1-H",
        ),
    )
    for ((x, y), words, spec), (p, q) in zip(spots, pull, strict=True):
        card(c, x - W, y - H, x + W, y + H)
        c.arrow(p, q, color="accent", width=1.1)
        if spec:
            spec, hi = spec.split("|")
            Mol(c, (x - 0.53, y - 0.06), spec, b=0.22, hi=hi)
        else:
            sugar(c, (x - 0.55, y), s=0.2, one="up", all=False, link=0.24, hi="O1 C1-O1")
        lines(c, (x - 0.1, y), words, pos="right", align="left", gap=0)
    c.text(
        (0, -1.2), "one carbon poor in electrons, the handle for five moves of the cell", pos="center", color="muted"
    )
