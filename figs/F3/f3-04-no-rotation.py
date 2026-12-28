"""F3, Chapter 4, fig:f3-04-no-rotation. A double bond cannot turn, so the chains on it are fixed on one side or on
opposite sides."""

import math

import numpy as np
from _f3_kit import CODE, Mol, Part, inch, lines, tick  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-04-no-rotation",
    size=(5.29, 2.8),
    alt="On the left, a carbon-carbon double bond drawn as two parallel lines, with a cloud shaded above and"
    " below the bond to show the second shared pair. A curved arrow tries to turn one end, and a large"
    " cross through it is labelled no turn, about 260 kilojoules per mole. On the right, two molecules."
    " The top one, labelled cis, has both chains leaving the double bond on the same side, so the whole"
    " molecule bends into a wide V. The bottom one, labelled trans, has the chains on opposite sides, so"
    " the molecule runs nearly straight. A note says cis bends, trans stays straight.")
def no_rotation(c):
    inch(c)
    p = Part(c, (0.95, 0.25))
    for s in (1, -1):
        p.path(
            [(0.42 * math.cos(t), 0.19 * s + 0.12 * math.sin(t)) for t in np.linspace(0, 2 * math.pi, 40)],
            color=None,
            fill=tint("accent", 0.72),
            closed=True,
        )
    Mol(p, (-0.22, 0), "C1:C 0,0; C2:C C1 0 =; H1:H C1 125; H2:H C1 -125; H3:H C2 55; H4:H C2 -55", b=0.44, width=1.2)
    p.spline([(0.72, -0.42), (0.88, -0.15), (0.88, 0.15), (0.72, 0.42)], arrow="->", color="muted", width=1.2)
    tick(p, (0.88, 0), 0.12, good=False)
    lines(c, (0.95, -0.5), "no turn,|about 260 kilojoules per mole", pos="below", gap=0)
    Mol(
        c,
        (2.75, 0.55),
        "C0 0,0; C1 C0 50; C2 C1 -10; C3 C2 50; C4 C3 0 =; C5 C4 -50; C6 C5 10; C7 C6 -50",
        b=0.3,
        hi="C3=C4",
        width=1.2,
    )
    c.text((4.85, 0.83), "cis", pos="center", color="accent")
    Mol(
        c,
        (2.55, -0.55),
        "C0 0,0; C1 C0 30; C2 C1 -30; C3 C2 30; C4 C3 -30 =; C5 C4 30; C6 C5 -30; C7 C6 30",
        b=0.3,
        hi="C3=C4",
        width=1.2,
    )
    c.text((4.85, -0.47), "trans", pos="center", color="accent")
    c.text((3.7, -0.95), "cis bends, trans stays straight", pos="center", color="muted")
