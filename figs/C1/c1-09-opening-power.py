"""C1, Chapter 9, fig:opening-power (index.md). One mitochondrion cut lengthwise: a smooth outer skin, an inner skin
folded into thin shelves (cristae), and a matrix that holds a ring of DNA and ribosome grains. Drawn as our own
cutaway from the shapes in alberts2023 and from electron tomograms in the open literature; the spec asks for a picture
like an electron tomogram, which bhb 0.2.1 cannot embed as a raster, so this is a schematic in the chapter style. One
unit of the canvas is one micrometre; a mitochondrion is about 1 to 2 micrometres long, drawn here about 1.5."""

from _c1_kit import inches
from bhb.figlib import figure
from _c1_09 import DNA, dna_ring, mito, ribosomes, scalebar


CODE = "C1"

LENGTH = 1.5          # the drawn length of the mitochondrion, in micrometres (alberts2023: 1 to 2 µm)
BAR = 0.5             # the scale bar, 500 nm = 0.5 µm


@figure("c1-09-opening-power", size=(5.3, 2.6),
        alt="A single mitochondrion in cutaway, drawn after electron tomograms. A smooth outer membrane wraps the"
            " whole body. An inner membrane lies just under it and folds deep into the inside in many thin"
            " shelves. The space between the folds is filled with a fine grey material, in which sit a small ring"
            " of DNA and many tiny dark grains.")
def opening_power(c):
    inches(c, 5.3, 2.6)
    assert LENGTH == 1.5 and BAR == 0.5
    long, wide = 4.7, 1.8
    folds = [(-0.6, 1, 0.72), (-0.45, -1, 0.7), (-0.3, 1, 0.76), (-0.15, -1, 0.72), (0.0, 1, 0.74), (0.15, -1, 0.76),
             (0.3, 1, 0.68), (0.45, -1, 0.74), (0.6, 1, 0.72)]
    to = mito(c, (2.59, 1.48), long, wide, folds, bend=0.1, lumen=0.1, gap=0.09, width=1.2)
    dna_ring(c, to(-0.79, -0.05), 0.2)
    ribosomes(c, [to(x, y) for x, y in ((-0.9, 0.35), (-0.72, -0.66), (-0.7, 0.62), (-0.52, 0.3), (-0.52, -0.68), (-0.37, 0.7),
                                        (-0.38, -0.3), (-0.22, 0.1), (-0.23, -0.72), (-0.07, 0.62), (-0.08, -0.2), (0.07, 0.3),
                                        (0.08, -0.66), (0.22, 0.72), (0.23, -0.05), (0.37, 0.35), (0.38, -0.7), (0.53, 0.72),
                                        (0.52, -0.35), (0.68, 0.1), (0.72, -0.6), (0.77, 0.6), (0.87, -0.1))])
    scalebar(c, (2.59, 0.24), long * BAR / LENGTH, r"0.5\ \mu\mathrm{m}")
