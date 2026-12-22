"""C1, Chapter 9, fig:opening-power (index.md). One mitochondrion cut lengthwise: a smooth outer skin, an inner skin
folded into thin shelves (cristae), and a matrix that holds a ring of DNA and ribosome grains. Drawn as our own
cutaway from the shapes in alberts2023 and from electron tomograms in the open literature; the spec asks for a picture
like an electron tomogram, which bhb 0.2.1 cannot embed as a raster, so this is a schematic in the chapter style. One
unit of the canvas is one micrometre; a mitochondrion is about 1 to 2 micrometres long, drawn here about 1.5."""

from bhb.figlib import figure

from _c1_09 import mito, scalebar

CODE = "C1"

LENGTH = 1.5          # the drawn length of the mitochondrion, in micrometres (alberts2023: 1 to 2 µm)
BAR = 0.5             # the scale bar, 500 nm = 0.5 µm


@figure("c1-09-opening-power", size=(5.3, 2.7),
        alt="One mitochondrion cut lengthwise. A smooth outer membrane wraps the body. An inner membrane lies just "
            "under it and folds deep into the inside in many thin shelves. The space around the shelves holds a small "
            "ring of DNA and many tiny grains.")
def opening_power(c):
    assert LENGTH == 1.5 and BAR == 0.5
    mito(c, 0.0, 0.0, LENGTH, 0.78, cristae=7, dna=True, ribos=9, seed=3)
    scalebar(c, (-BAR / 2, -0.64), BAR, r"0.5\ \mu\mathrm{m}")
