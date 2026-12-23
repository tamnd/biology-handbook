"""F2, Chapter 16, fig:haem. The haem group: an iron atom held by four nitrogen atoms of a flat ring, with oxygen
bound on one side and the globin chain on the other. Schematic; the iron and oxygen follow PDB entry 1HHO."""

from _f2_16 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-16-haem", size=(w(0.8), 3.1), aspect="auto",
        alt="A schematic haem group. A flat square ring, the porphyrin, lies in the middle. At its centre is an iron"
            " atom. Four nitrogen atoms, one from each side of the ring, point inward and bond to the iron, holding it"
            " in the plane. Above the iron a small oxygen molecule, two joined atoms, is bound by a short bond. Below"
            " the iron a bond runs down to a label reading to the globin chain, a histidine. A note reads iron here"
            " cycles between iron two and iron three as it binds and gives up oxygen.")
def haem(c):
    cx, cy = 3.3, 3.2
    # the porphyrin ring as a flat square
    c.rounded_rect(cx - 1.25, cy - 1.25, cx + 1.25, cy + 1.25, 0.25, color="ink", width=1.1, fill="light")
    # the four nitrogen atoms pointing inward, bonded to iron
    for dx, dy, pos in [(0.9, 0, "right"), (-0.9, 0, "left"), (0, 0.9, "above"), (0, -0.9, "below")]:
        c.path([(cx, cy), (cx + dx, cy + dy)], color="ink", width=0.9)
        c.circle((cx + dx, cy + dy), 0.2, color="ink", width=0.9, fill="white")
        c.text((cx + dx, cy + dy), r"\mathrm{N}", pos="center", size="footnotesize", color="ink", math=True)
    # the iron
    c.circle((cx, cy), 0.3, color="accent", width=1.1, fill="accent")
    c.text((cx + 0.5, cy - 0.45), r"\mathrm{Fe}", pos="center", size="footnotesize", color="ink", math=True)
    # the bound oxygen, above
    c.path([(cx, cy + 0.3), (cx, cy + 1.75)], color="ink", width=0.9)
    c.circle((cx - 0.11, cy + 1.9), 0.13, color="ink", width=0.9, fill="muted")
    c.circle((cx + 0.11, cy + 1.9), 0.13, color="ink", width=0.9, fill="muted")
    c.text((cx + 0.55, cy + 1.9), r"\mathrm{O_2}", pos="right", size="footnotesize", color="ink", math=True)
    # the globin chain, below
    c.path([(cx, cy - 0.3), (cx, cy - 1.95)], color="ink", width=0.9)
    c.text((cx, cy - 2.1), "to the globin chain", pos="below", size="footnotesize", color="mutedtext")
    c.text((cx, cy - 2.4), "(a histidine)", pos="below", size="footnotesize", color="mutedtext")
    # the note on the iron cycle
    c.text((cx, cy + 2.55), r"\mathrm{Fe^{2+}} \rightleftharpoons \mathrm{Fe^{3+}}", pos="above",
           size="footnotesize", color="accent", math=True)
