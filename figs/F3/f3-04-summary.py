"""F3, Chapter 4, fig:f3-04-summary. From the turning bond and the locked bond to the packing of the chains."""

import numpy as np

from _f3_04 import drop, ice, newman
from _f3_kit import CODE, Mol, card, chair, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-summary", size=(5.02, 2.6),
        alt="A line of three boxes joined by arrows. First box, a single bond turns freely, with a small"
            " staggered Newman icon. An arrow to the second box, the chain prefers its roomy shapes, straight"
            " zigzag or chair ring. A second input from below, a double bond is locked and a cis one bends the"
            " chain, feeds the third box. Third box, the shape decides how the chain packs, so whether a fat is"
            " solid or liquid, with a block and a drop.")
def summary(c):
    inch(c)
    for x0, x1, y0, y1 in ((0, 1.45, 0, 1.3), (1.75, 3.2, 0, 1.3), (3.5, 4.95, 0, 1.3), (0.75, 3.2, -0.95, -0.2)):
        card(c, x0, y0, x1, y1)
    lines(c, (0.72, 1.23), "a single bond|turns freely", pos="below", gap=0)
    newman(c, (0.72, 0.4), (90, 210, 330), (30, 150, 270), r=0.17, far=0.31)
    lines(c, (2.47, 1.23), "the chain prefers|its roomy shapes", pos="below", gap=0)
    c.polyline([(1.9 + 0.1 * i, 0.36 + (0.03 if i % 2 else -0.03)) for i in range(6)], width=1.2)
    c.polygon([np.array([2.8, 0.38]) + 0.23 * r for r in chair()[0]], width=1.2)
    lines(c, (4.22, 1.23), "the shape sets|how the chain packs", pos="below", gap=0)
    ice(c, (3.87, 0.44), 0.22)
    drop(c, (4.55, 0.42), 0.12)
    c.text((3.92, 0.27), "solid", pos="below")
    c.text((4.55, 0.27), "liquid", pos="below")
    lines(c, (0.88, -0.575), "a double bond is locked,|a cis one bends the chain", pos="right", align="left", gap=0)
    Mol(c, (2.55, -0.62), "C1 0,0; C2 C1 -10; C3 C2 50; C4 C3 0 =; C5 C4 -50; C6 C5 10", b=0.12, hi="C3=C4")
    c.arrow((1.48, 0.65), (1.72, 0.65), width=1.0)
    c.arrow((3.23, 0.65), (3.47, 0.65), width=1.0)
    c.path([(3.23, -0.575), (4.22, -0.575), (4.22, -0.03)], width=1.0, arrow="->", color="accent")
