"""F1, Chapter 9, fig:opening-plate. The three making-machines of a cell, each an assembly line adding monomers to a
growing chain in one second. The ribosome adds about 20, the RNA polymerase about 60, and the DNA polymerase about
1000, shown by a longer finished chain in the same time. Rates gathered in Milo and Phillips [milo2015].
"""

from _f1_09 import CODE, bead_chain, clock, w  # noqa: F401
from bhb.figlib import figure


ROWS = [(2.05, "ribosome", "protein, about 20 a second", 20), (1.25, "RNA polymerase", "RNA, about 60 a second", 60),
        (0.45, "DNA polymerase", "DNA, about 1000 a second", 1000)]
PER_BEAD = 20           # monomers that one bead stands for


@figure("f1-09-opening-plate", size=(w(1), 2.55), aspect="equal",
        alt="Three assembly lines drawn one above the other, each a track with a machine on it that adds beads"
            " to a growing chain. The top line is a ribosome building a protein, and it adds about twenty units"
            " each second, drawn as one bead. The middle line is an RNA polymerase copying DNA into RNA, and it"
            " adds about sixty units each second, drawn as three beads. The bottom line is a DNA polymerase"
            " copying DNA, and it adds about a thousand units each second, drawn as a chain of fifty beads in"
            " the same time. A note says that one bead stands for twenty monomers. A clock beside the three"
            " lines reads one second. The picture shows that the three making-machines of a cell run at"
            " different, measured speeds.")
def opening_plate(c):
    # the unit of the canvas is one inch
    for y, name, rate, n in ROWS:
        c.segment((0.05, y - 0.17), (4.35, y - 0.17), color="muted", width=0.8)
        c.rounded_rect(0.12, y - 0.14, 0.57, y + 0.14, 0.08, color="ink", width=1.1, fill="light")
        bead_chain(c, 0.615, y, n // PER_BEAD, 0.074, 0.033)
        c.text((0.05, y + 0.31), "\\strut " + name, pos="right", size="footnotesize", gap=0)
        c.text((1.25, y + 0.31), "\\strut " + rate, pos="right", size="footnotesize", color="mutedtext", gap=0)
    clock(c, 4.88, 1.3, 0.28, "1 second")
    c.text((0.05, 0.08), "\\strut one bead stands for 20 monomers", pos="right", size="footnotesize", color="mutedtext",
           gap=0)
