"""F1, Chapter 9, fig:opening-plate. The three making-machines of a cell, each an assembly line adding monomers to a

growing chain in one second. The ribosome adds about 20, the RNA polymerase about 60, and the DNA polymerase about
1000, shown by a longer finished chain in the same time. Rates gathered in Milo and Phillips [milo2015].
"""

from _f1_09 import CODE, bead_chain, clock, machine, ribosome, w  # noqa: F401
from bhb.figlib import figure

ROWS = [
    (8.4, "ribosome", "protein, about 20 a second", 5, "bead"),
    (5.0, "RNA polymerase", "RNA, about 60 a second", 8, "bead"),
    (1.6, "DNA polymerase", "DNA, about 1000 a second", 15, "bead"),
]


@figure("f1-09-opening-plate", size=(w(1), 3.4), aspect="auto",
        alt="Three assembly lines drawn one above the other, each a track with a machine on it that adds beads to a"
            " growing chain. The top line is a ribosome building a protein, and it adds about twenty beads each second."
            " The middle line is an RNA polymerase copying DNA into RNA, and it adds about sixty beads each second. The"
            " bottom line is a DNA polymerase copying DNA, and it adds about a thousand beads each second, shown by a"
            " much longer finished chain in the same time. A clock beside the three lines reads one second. The picture"
            " shows that the three making-machines of a cell run at different, measured speeds.")
def opening_plate(c):
    xm = 3.4               # the machine sits here on every track
    for y, name, rate, n, _ in ROWS:
        c.segment((1.2, y - 0.95), (16.5, y - 0.95), color="muted", width=0.8)
        bead_chain(c, xm + 1.3, y, n, 0.78, 0.33)
        machine(c, xm, y, s=0.95)
        c.text((1.0, y), name, pos="left", size="footnotesize")
        c.text((xm, y + 1.15), rate, pos="above", size="footnotesize", color="mutedtext")
    clock(c, 17.6, 5.0, 1.0, "1 second")
