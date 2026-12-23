"""F1, Chapter 1, fig:opening-plate. A ladder of twelve living things and molecules, one panel for each factor of

ten, from a water molecule at 0.1 nanometre to a blue whale at 10 metres. Every panel carries a scale bar, drawn the
same length in every panel but labelled with that panel's decade, so the drawn size of each thing against its bar
shows how it compares with the decade. Schematic drawings; the true sizes are in the captions and the alt text. Micro
sizes from Cell Biology by the Numbers [milo2015]; the blue whale from [goldbogen2019].
"""

from _f1_01 import (CODE, animal_cell, bee, blob, cat, molecule,  # noqa: F401
                    mouse, ribosome, rod, virus, w, whale)
from bhb.figlib import bio, figure

BAR = 3.0                      # the scale bar is this many canvas units in every panel
CX, CY = 5.0, 6.2              # where the thing sits in each panel


def size(ratio):               # the drawn size of a thing, in canvas units, from its size in decades
    return max(1.2, min(8.5, ratio * BAR))


@figure("f1-01-opening-plate", size=(w(0.95), 3.6), panels=12, cols=4, aspect="equal",
        alt="Twelve small panels in a grid, a ladder of sizes with one panel for every factor of ten from a tenth of"
            " a nanometre to ten metres. Each panel holds one drawn thing and a scale bar of the same drawn length,"
            " labelled with that panel's unit, so the size of the thing against the bar shows how big it is. The"
            " panels, in order: a water molecule at 0.3 nanometres with a bar of 0.1 nanometre; a strand of DNA 2"
            " nanometres wide with a bar of 1 nanometre; a ribosome of 25 nanometres with a bar of 10 nanometres; a"
            " virus of 100 nanometres with a bar of 100 nanometres; an Escherichia coli rod 2 micrometres long with"
            " a bar of 1 micrometre; an animal cell 15 micrometres across with a bar of 10 micrometres; a human hair"
            " 0.08 millimetre wide with a bar of 0.1 millimetre; a grain of sand 1 millimetre across with a bar of 1"
            " millimetre; a honey bee 1.2 centimetres long with a bar of 1 centimetre; a mouse 9 centimetres long"
            " with a bar of 10 centimetres; a cat 0.5 metre long with a bar of 1 metre; and a blue whale 30 metres"
            " long with a bar of 10 metres. Each step up the ladder is ten times the last.")
def opening_plate(*ps):
    def bar(c, text):
        bio.scale_bar(c, (CX - BAR / 2, 1.6), BAR, text=text)

    # 1. a water molecule, 0.3 nm, with a bar of 0.1 nm (ratio 3)
    c = ps[0]
    molecule(c, CX, CY, r=size(3) / 4)
    bar(c, "0.1 nm")
    c.caption = "water, 0.3 nm"

    # 2. the width of a DNA double helix, 2 nm, with a bar of 1 nm (ratio 2)
    c = ps[1]
    hw = size(2) / 2
    for dx in (-hw, hw):
        c.spline([(CX + dx, CY - 3), (CX - dx, CY - 1), (CX + dx, CY + 1), (CX - dx, CY + 3)], width=1.1)
    bar(c, "1 nm")
    c.caption = "DNA, 2 nm wide"

    # 3. a ribosome, 25 nm, with a bar of 10 nm (ratio 2.5)
    c = ps[2]
    ribosome(c, CX, CY, r=size(2.5) / 2.6)
    bar(c, "10 nm")
    c.caption = "ribosome, 25 nm"

    # 4. a virus, 100 nm, with a bar of 100 nm (ratio 1)
    c = ps[3]
    virus(c, CX, CY, r=size(1) / 2.7)
    bar(c, "100 nm")
    c.caption = "a virus, 100 nm"

    # 5. Escherichia coli, 2 um long, with a bar of 1 um (ratio 2)
    c = ps[4]
    rod(c, CX, CY, half=size(2) / 2, r=size(2) / 5)
    bar(c, "1 µm")
    c.caption = "E. coli, 2 µm"

    # 6. an animal cell, 15 um, with a bar of 10 um (ratio 1.5)
    c = ps[5]
    animal_cell(c, CX, CY, r=size(1.5) / 2)
    bar(c, "10 µm")
    c.caption = "an animal cell, 15 µm"

    # 7. a human hair, 0.08 mm wide, with a bar of 0.1 mm (ratio 0.8)
    c = ps[6]
    hw = size(0.8) / 2
    c.rounded_rect(CX - hw, CY - 3.2, CX + hw, CY + 3.2, hw, width=1.2, fill="white")
    bar(c, "0.1 mm")
    c.caption = "a hair, 0.08 mm"

    # 8. a grain of sand, 1 mm, with a bar of 1 mm (ratio 1)
    c = ps[7]
    blob(c, CX, CY, size(1) / 2, size(1) / 2.4, seed=2.0)
    bar(c, "1 mm")
    c.caption = "a grain of sand, 1 mm"

    # 9. a honey bee, 1.2 cm, with a bar of 1 cm (ratio 1.2)
    c = ps[8]
    bee(c, CX, CY)
    bar(c, "1 cm")
    c.caption = "a honey bee, 1.2 cm"

    # 10. a mouse, 9 cm, with a bar of 10 cm (ratio 0.9)
    c = ps[9]
    mouse(c, CX, CY)
    bar(c, "10 cm")
    c.caption = "a mouse, 9 cm"

    # 11. a cat, 0.5 m, with a bar of 1 m (ratio 0.5)
    c = ps[10]
    cat(c, CX, CY)
    bar(c, "1 m")
    c.caption = "a cat, 0.5 m"

    # 12. a blue whale, 30 m, with a bar of 10 m (ratio 3)
    c = ps[11]
    whale(c, CX, CY)
    bar(c, "10 m")
    c.caption = "a blue whale, 30 m"
