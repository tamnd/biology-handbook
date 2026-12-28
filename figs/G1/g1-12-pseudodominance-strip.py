"""G1, Chapter 12, fig:g1-12-pseudodominance-strip (01-a-piece-goes-missing.md). A deletion uncovers a recessive in
three steps: a heterozygote where A masks a, a deletion that removes A, and the lone recessive a showing on its own.
The panels match mech:g1-12-pseudodominance. Our own drawing, not to scale."""

from bhb.figlib import figure

from _g1_12 import hbar, tick

CODE = "G1"

PANELS = 3           # one panel for each step of mech:g1-12-pseudodominance


def gene(c, x, y, letter, filled, colour="ink"):
    """A gene on a chromosome: a dot (filled for the dominant allele, open for the recessive) with its letter above."""
    c.circle((x, y), 0.22, color=colour, width=1.1, fill=(colour if filled else "white"))
    c.text((x, y + 0.7), letter, pos="above", color=colour)


@figure("g1-12-pseudodominance-strip", size=(5.29, 2.0), panels=3, cols=3,
        alt="Three panels of two chromosomes drawn as horizontal bars, one above the other. Panel 1: both bars whole; "
            "the top bar carries a filled dot labelled A and the bottom bar an open dot labelled a at the same place, "
            "so the dominant A trait shows. Panel 2: the top bar now has a gap where A was, marked as removed, while "
            "the bottom bar still carries a. Panel 3: only the open dot a is left on the bottom bar, highlighted, with "
            "nothing opposite it, so the recessive a trait shows.")
def pseudodominance_strip(p1, p2, p3):
    for p in (p1, p2, p3):
        hbar(p, 1.0, 9.0, 1.6, hw=0.3)                 # bottom chromosome, always whole, carries a
    # panel 1: heterozygote, A masks a
    hbar(p1, 1.0, 9.0, 4.6, hw=0.3)
    gene(p1, 5.0, 4.6, "A", True)
    gene(p1, 5.0, 1.6, "a", False)
    p1.caption = "A masks a"
    # panel 2: a deletion removes the piece carrying A, leaving a gap
    hbar(p2, 1.0, 3.6, 4.6, hw=0.3)
    hbar(p2, 6.4, 9.0, 4.6, hw=0.3)
    tick(p2, 5.0, 4.6, ok=False, s=0.28)       # A removed
    p2.label((5.0, 5.3), "A removed", pos="above", color="muted", math=False)
    gene(p2, 5.0, 1.6, "a", False)
    p2.caption = "deletion removes A"
    # panel 3: only a is left, so the recessive shows
    hbar(p3, 1.0, 3.6, 4.6, hw=0.3)
    hbar(p3, 6.4, 9.0, 4.6, hw=0.3)
    p3.circle((5.0, 1.6), 0.42, color="accent", width=1.3)
    gene(p3, 5.0, 1.6, "a", False)
    p3.label((5.8, 2.75), "shows", pos="right", color="accent", math=False)
    p3.caption = "a shows: pseudodominance"
