"""C1, Chapter 4, fig:opening. A window into the cytoplasm of E. coli, drawn to scale. Lengths in nanometres."""

import numpy as np

from _c1_04 import NUCLEIC, PROTEIN, SMALL, WATER, ribosome_at

from bhb.figlib import FULL, figure, tint
from bhb.figlib.bio import shape

CODE = "C1"

WIN = 100.0        # the window is 100 nm on a side, at a magnification of about one million
DEPTH = 10.0       # the slice we look through is about 10 nm deep (a couple of proteins thick)
CELL_NM3 = 1.0e9   # E. coli is about 1 micrometre cubed, which is 1e9 cubic nanometres
PROTEINS, RIBOSOMES = 3.0e6, 1.8e4      # the whole-cell counts [@milo2013] [@bremer1996]


@figure("c1-04-opening", size=(FULL, 3.4),
        alt="A square window one hundred nanometres on a side into the cytoplasm of E. coli, drawn to scale. The "
            "space is almost full of molecules. Ribosomes are drawn as clusters of two lumps about twenty "
            "nanometres across. Folded proteins of many sizes, three to eight nanometres, fill most of the room. Long "
            "thin strands of messenger RNA and transfer RNA wind between them, and a tangle of DNA double strand lies "
            "along one edge. A pale wash of water with tiny dots for ions fills the narrow gaps. A bar marks one "
            "hundred nanometres. There is almost no open water: the big molecules nearly touch.")
def opening(c):
    frac = WIN * WIN * DEPTH / CELL_NM3
    proteins = round(PROTEINS * frac)
    ribosomes = round(RIBOSOMES * frac)
    assert proteins == 300 and ribosomes == 2      # the count in this 100 by 100 by 10 nm slice

    square = np.array([(0, 0), (WIN, 0), (WIN, WIN), (0, WIN)], float)
    c.polygon(square, fill=tint(WATER, 0.7), color="ink", width=0.8)      # the pale water medium
    room = shape.Room(square, cell=1.4, margin=0.4)
    rs = shape.rng("opening")

    # A tangle of DNA double strand along the left edge.
    dna_region = np.array([(0, 0), (16, 0), (16, WIN), (0, WIN)], float)
    dna = shape.thread(dna_region, shape.rng("dna"), total=260.0, step=3.0, turn=0.7)
    c.path(dna, color=tint(NUCLEIC, 0.2), width=1.3)
    room.take_line(dna, wide=5.0)

    # A few long strands of messenger RNA and shorter transfer RNA, winding through the gaps.
    for i in range(3):
        base = room.spots(rs, 1)
        if not len(base):
            continue
        strand = shape.thread(square, shape.rng("mrna", i), total=rs.uniform(60, 90), step=3.0, turn=0.9,
                              start=base[0])
        c.path(strand, color=tint(NUCLEIC, 0.35), width=1.0)
        room.take_line(strand, wide=3.0)

    # The ribosomes: the most common large machine, two lumps about 20 nm across.
    placed = 0
    for i in range(10):
        at = room.spots(rs, 1)
        if len(at) and room.is_free(shape.place(shape.blob(11.0, n=12), at=at[0])):
            ribosome_at(c, at[0], seed=1000 + i)
            room.take(shape.place(shape.blob(11.0, n=16), at=at[0]), margin=0.5)
            placed += 1
            if placed >= ribosomes:
                break

    # Folded proteins of many sizes, 3 to 8 nm across, packed until they nearly touch.
    drawn = 0
    for i in range(400):
        r = rs.uniform(1.6, 4.0)      # radius, so 3 to 8 nm across
        pts = room.fit(lambda at, r=r, i=i: shape.place(shape.blob(r, rough=0.18, rs=shape.rng("prot", i), n=16),
                                                        at=at), rs, margin=0.2)
        if pts is not None:
            c.polygon(pts, fill=tint(PROTEIN, 0.55), color="ink", width=0.4)
            drawn += 1
    assert drawn > 60      # the window is packed with big molecules

    # Tiny dots for ions in the narrow gaps that are left.
    for p in room.scatter(rs, 60, apart=2.0):
        c.circle(p, 0.5, fill=tint(SMALL, 0.4), color=SMALL, width=0.2)

    # The scale bar: 100 nm, the full width of the window.
    c.segment((0, -5), (WIN, -5), color="ink", width=1.6)
    c.text((WIN / 2, -7), r"\text{100 nm}", pos="below", color="ink")
    c.text((WIN / 2, WIN + 3), rf"\text{{about }}{proteins}\text{{ proteins and }}{ribosomes}\text{{ ribosomes}}",
           pos="center", color="mutedtext")
