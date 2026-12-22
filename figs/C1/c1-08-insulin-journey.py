"""C1, Chapter 8, fig:insulin-journey. The six steps of mech:insulin-journey, the strip of six, from the endoplasmic
reticulum to the blood. At every leg the cargo rides in a carrier, and the cut that makes insulin happens late,
inside the granule. A short flow arrow runs under each panel, so the strip reads as one road. The panels are lettered
to match the six numbered steps of the text. A drawing of our own, not to scale.

The granule is 250 nm across and its dense core 198 nm, with about 60,000 insulin molecules (asai2022)."""

from bhb.figlib import figure, tint

from _c1_08 import BLOOD, CARGO, FLOW, GRAIN, MEMBRANE, cargo_dot, golgi_patch, grain, vesicle

CODE = "C1"

PANELS = 6

GRANULE_NM = 250        # the granule is 250 nm across (asai2022)
CORE_NM = 198           # its dense core is 198 nm (asai2022)
INSULIN_PER = 60000     # about 60,000 insulin molecules per granule (asai2022)


def band(c, fam, y=-1.3, h=0.42):
    """A short run of membrane as a band across the panel."""
    c.polygon([(-3, y), (3, y), (3, y - h), (-3, y - h)], fill=tint(fam, 0.4), color=fam, width=0.6)


def road(c):
    """The flow of the road under a panel: a short smooth arrow to the right."""
    c.arrow((-2.5, -2.7), (2.5, -2.7), color=FLOW, width=1.4)


@figure("c1-08-insulin-journey", size=(4.5, 2.2), panels=6,
        alt="A strip of six panels along a cell, from the nucleus to a blood vessel. One: a ribosome feeds a chain "
            "into the endoplasmic reticulum. Two: the chain folds with three cross-links. Three: a small bag carries "
            "it to a stack of sacs. Four: it leaves the stack packed in a larger grain. Five: inside the grain the "
            "chain is cut and the pieces pack into a dark core. Six: the grain fuses with the cell membrane and "
            "empties into the vessel.")
def insulin_journey(p1, p2, p3, p4, p5, p6):
    assert GRANULE_NM == 250 and CORE_NM == 198 and INSULIN_PER == 60000
    for p in (p1, p2, p3, p4, p5, p6):
        p.view(-3.0, 3.0, -3.2, 3.2)

    # 1. proinsulin folded in the endoplasmic reticulum
    band(p1, MEMBRANE, y=1.6)
    blob = [(0, 0.8), (0.8, 0.5), (0.9, -0.4), (0.2, -0.9), (-0.7, -0.5), (-0.8, 0.4)]
    p1.polygon(blob, fill=tint(CARGO, 0.25), color=CARGO, width=0.9)
    p1.caption = "folds in the ER"
    road(p1)

    # 2. a COPII vesicle carries it to the Golgi
    vesicle(p2, (0, 0.4), 0.9)
    p2.arrow((-1.6, 1.4), (1.6, -0.6), color="ink", width=0.9)
    p2.caption = "a carrier"
    road(p2)

    # 3. moves cis to trans through the Golgi
    golgi_patch(p3, (0, 0.2), 2.4, 2.6, sacs=5)
    p3.arrow((0, -1.1), (0, 1.5), color=CARGO, width=1.1)
    p3.caption = "Golgi"
    road(p3)

    # 4. packed into a young granule at the trans face
    golgi_patch(p4, (0, 1.6), 2.0, 1.0, sacs=3)
    grain(p4, (0, -0.4), 1.0, core=False)
    cargo_dot(p4, (0, -0.4), 0.3)
    p4.caption = "packed away"
    road(p4)

    # 5. the cut inside the granule makes insulin and C-peptide, which crystallise into a dense core
    grain(p5, (0, 0.3), 1.5, core=True)
    p5.label((0, 2.1), "250 nm", pos="above", color=GRAIN, math=False)
    p5.label((0, 0.3), "198 nm", pos="center", color="white", math=False)
    p5.caption = "the cut"
    road(p5)

    # 6. the granule fuses with the membrane and empties insulin into the blood
    band(p6, MEMBRANE, y=0.2)
    p6.polygon([(-3, -0.2), (3, -0.2), (3, -1.2), (-3, -1.2)], fill=tint(BLOOD, 0.7), color=BLOOD, width=0.6)
    grain(p6, (0, 1.3), 0.8, core=False)
    for dx in (-0.5, 0.0, 0.5):
        cargo_dot(p6, (dx, -0.7), 0.16)
    p6.caption = "into the blood"
    road(p6)
