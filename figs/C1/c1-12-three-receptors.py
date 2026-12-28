"""C1, Chapter 12, fig:three-receptors. Three kinds of receptor in the skin, side by side. Left, an ion channel
receptor: the signal binds and a central pore opens, so charged particles flow through. Middle, a G protein coupled
receptor: a seven-helix bundle whose three-part G protein splits and one part slides away. Right, an enzyme linked
receptor: two copies come together when the signal binds and their inner ends gain phosphate tags. Each turns a
molecule outside into an action inside, and they differ in speed. A drawing of our own, not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure
from bhb.figlib import tint
from _c1_12 import (GPROTEIN, RECEPTOR, RESPONSE, alpha, dot, enzyme, gate, partner, patch, pocket, seven, tag, twin, wide7)


CODE = "C1"


@figure("c1-12-three-receptors", size=(5.3, 2.7), alt="Three receptors in the skin, each with a rust-red signal molecule outside. Left, an ion channel "
            "receptor: two plum walls with a central pore that has opened, and orange charged particles marked plus "
            "flow down through it; it acts in about a thousandth of a second. Middle, a G protein coupled receptor: a "
            "seven-helix bundle whose three-part green G protein has split, one part sliding away; it acts in seconds. "
            "Right, an enzyme linked receptor: two copies have come together and their inner ends carry phosphate "
            "tags; it acts in minutes to hours.")
def three_receptors(c):
    inches(c, 5.3, 2.7)
    wide, y0, y1, y = 1.42, 0.68, 2.5, 1.72
    words = (r"ion channel:\\opens a gate,\\about 0.001 s", r"G protein coupled:\\frees a G protein,\\seconds",
             r"enzyme linked:\\adds phosphate,\\minutes to hours")
    x = [0.62 + 1.55 * k for k in range(3)]
    mid = [a + wide / 2 for a in x]
    holes = ([(mid[0] - 0.21, mid[0] + 0.21)], [(mid[1] - 0.33 - wide7(), mid[1] - 0.33 + wide7())],
             [(mid[2] - 0.13, mid[2] - 0.05), (mid[2] + 0.05, mid[2] + 0.13)])
    for k in range(3):
        patch(c, x[k], x[k] + wide, y0, y1, y, holes[k])
        lines(c, (mid[k], y0 - 0.04), words[k], pos="below", gap=1)
    # The gate, with the signal on its rim, and ions that run through.
    m = mid[0]
    gate(c, m, y, high=0.42, half=0.15, gap=0.12)
    dot(c, (m - 0.14, y + 0.27))
    for u, v in ((0.0, 0.62), (0.12, 0.48), (0.02, 0.36), (0.0, -0.4), (-0.14, -0.55), (0.15, -0.62), (0.02, -0.78)):
        c.circle((m + u, y + v), 0.028, fill=RESPONSE, color=None)
    c.arrow((m, y + 0.3), (m, y - 0.32), color=RESPONSE)
    # The seven rods; the G protein leaves in two pieces.
    m = mid[1] - 0.33
    seven(c, m, y, lit=True)
    dot(c, pocket(m, y))
    partner(c, (m - 0.12, y - 0.42))
    alpha(c, (m + 0.72, y - 0.44))
    c.arrow((m + 0.05, y - 0.44), (m + 0.56, y - 0.44), color=GPROTEIN)
    # Two copies that the signal has brought together, with their tags.
    m = mid[2]
    twin(c, m, y)
    dot(c, (m, y + 0.42))
    for s in (-1, 1):
        tag(c, (m + s * 0.24, y - 0.38))
        c.arrow((m + s * 0.62, y + 0.25), (m + s * 0.27, y + 0.25), color=RECEPTOR)
    c.text((0.58, 2.2), "outside", pos="left", color="muted", gap=0)
    c.text((0.58, 1.1), "inside", pos="left", color="muted", gap=0)
