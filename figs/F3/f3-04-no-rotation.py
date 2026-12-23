"""F3, Chapter 4, fig:no-rotation. Left: a double bond cannot turn, because its second shared pair, the cloud above
and below, would have to tear. Right: the chains on a double bond are therefore fixed. On the same side, cis, the
chain bends into a wide V; on opposite sides, trans, the chain runs nearly straight."""

import numpy as np

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure


def oval(cx, cy, rx, ry, n=48):
    a = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return [(cx + rx * np.cos(t), cy + ry * np.sin(t)) for t in a]


@figure("f3-04-no-rotation", size=(w(1), 2.6),
        alt="On the left, a carbon-carbon double bond drawn as two parallel lines, with a shaded cloud above and"
            " below the bond to show the second shared pair. A curved arrow tries to turn one end, and a large cross"
            " through it is labelled no turn, about 260 kilojoules per mole. On the right, two molecules. The top"
            " one, labelled cis, has both chains leaving the double bond on the same side, so the whole molecule"
            " bends into a wide V. The bottom one, labelled trans, has the chains on opposite sides, so the molecule"
            " runs nearly straight.")
def no_rotation(c):
    # --- left panel: the locked double bond with its cloud
    lx = -3.2
    a, b = (lx - 0.7, 0.0), (lx + 0.7, 0.0)
    c.region(oval(lx, 0.55, 0.95, 0.42), color="accent", k=0.78)
    c.region(oval(lx, -0.55, 0.95, 0.42), color="accent", k=0.78)
    c.segment((a[0], 0.09), (b[0], 0.09), color="ink", width=1.4)
    c.segment((a[0], -0.09), (b[0], -0.09), color="ink", width=1.4)
    c.point(a, color="ink", r=2.0)
    c.point(b, color="ink", r=2.0)
    # a curved arrow for the attempted turn, with a cross over it
    c.arc((b[0], 0.0), 0.75, 40, 150, color="ink", width=0.9, arrow="->")
    c.segment((lx - 0.5, 1.5), (lx + 0.5, 0.9), color="accent", width=1.6)
    c.segment((lx - 0.5, 0.9), (lx + 0.5, 1.5), color="accent", width=1.6)
    c.text((lx, -1.6), "no turn: about 260 kJ/mol", pos="center", size="footnotesize", color="ink")

    # --- right panel: cis bends, trans stays straight
    # cis: double bond horizontal, both chains leave upward (same side)
    cx, cyt = 2.6, 1.0
    c.segment((cx - 0.45, cyt + 0.08), (cx + 0.45, cyt + 0.08), color="ink", width=1.3)
    c.segment((cx - 0.45, cyt - 0.08), (cx + 0.45, cyt - 0.08), color="ink", width=1.3)
    c.segment((cx - 0.45, cyt), (cx - 1.4, cyt + 0.85), color="ink", width=1.3)
    c.segment((cx + 0.45, cyt), (cx + 1.4, cyt + 0.85), color="ink", width=1.3)
    c.text((cx, cyt - 0.7), "cis: bends", pos="center", size="footnotesize")

    # trans: chains leave on opposite sides, nearly straight
    cyb = -1.3
    c.segment((cx - 0.45, cyb + 0.08), (cx + 0.45, cyb + 0.08), color="ink", width=1.3)
    c.segment((cx - 0.45, cyb - 0.08), (cx + 0.45, cyb - 0.08), color="ink", width=1.3)
    c.segment((cx - 0.45, cyb), (cx - 1.4, cyb - 0.75), color="ink", width=1.3)
    c.segment((cx + 0.45, cyb), (cx + 1.4, cyb + 0.75), color="ink", width=1.3)
    c.text((cx, cyb - 1.15), "trans: nearly straight", pos="center", size="footnotesize")
