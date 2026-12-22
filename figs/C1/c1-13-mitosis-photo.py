"""C1, Chapter 13, fig:mitosis-photo. Four dividing cells as they look down a stained light microscope, at prophase,
metaphase, anaphase and telophase. This library cannot embed a raster photograph, so this is a drawing of our own, a
schematic stand-in for the micrograph: the chromosomes are drawn dark as the stain shows them, the spindle as fine
lines. Schematic, not to scale."""

from bhb.figlib import figure

from _c1_13 import FOLLOW, cell, chromo_rod, chromo_x, fibre, nucleus, pole

CODE = "C1"

XS = (1.6, 4.6, 7.6, 10.6)
R = 1.25
LP = lambda cx: (cx - 1.05, 0)   # noqa: E731  a pole near the left edge of a cell
RP = lambda cx: (cx + 1.05, 0)   # noqa: E731  a pole near the right edge


@figure("c1-13-mitosis-photo", size=(4.5, 1.9),
        alt="Four dividing cells in a row as seen down a stained light microscope, a schematic stand-in for a "
            "photograph. Prophase: a round cell with short dark paired rods condensing inside a fading nucleus. "
            "Metaphase: the chromosomes in a tight dark row across the middle, with fine spindle fibres to each side. "
            "Anaphase: two groups of chromosomes moving apart. Telophase: two groups at the ends with a shallow "
            "furrow between them.")
def mitosis_photo(c):
    stages = ("prophase", "metaphase", "anaphase", "telophase")
    for cx, stage in zip(XS, stages):
        cell(c, (cx, 0), R)
        c.text((cx, -R - 0.15), stage, pos="below", color="muted", size="footnotesize")

    # prophase: condensing paired rods in a fading nucleus
    cx = XS[0]
    nucleus(c, (cx, 0), 0.85, dashed=True, fill=False)
    chromo_x(c, (cx - 0.3, 0.25), h=0.3, spread=0.12, color=FOLLOW, width=2.4)
    chromo_x(c, (cx + 0.3, 0.1), h=0.3, spread=0.12, width=2.4)
    chromo_x(c, (cx, -0.4), h=0.3, spread=0.12, width=2.4)

    # metaphase: a tight row across the middle
    cx = XS[1]
    pole(c, LP(cx), reach=0.28)
    pole(c, RP(cx), reach=0.28)
    for dy, acc in ((0.55, False), (0.0, True), (-0.55, False)):
        chromo_x(c, (cx, dy), h=0.28, spread=0.12, color=FOLLOW if acc else "dna", width=2.4)
        fibre(c, LP(cx), (cx - 0.13, dy))
        fibre(c, RP(cx), (cx + 0.13, dy))

    # anaphase: two groups moving apart
    cx = XS[2]
    pole(c, LP(cx), reach=0.28)
    pole(c, RP(cx), reach=0.28)
    for dy, acc in ((0.5, False), (0.0, True), (-0.5, False)):
        chromo_rod(c, (cx - 0.5, dy), h=0.24, color=FOLLOW if acc else "dna", width=2.4)
        chromo_rod(c, (cx + 0.5, dy), h=0.24, color=FOLLOW if acc else "dna", width=2.4)

    # telophase: two groups at the ends, a shallow furrow
    cx = XS[3]
    for sx in (-0.6, 0.6):
        for dy in (0.3, 0.0, -0.3):
            chromo_rod(c, (cx + sx, dy), h=0.2, color="dna", width=2.4)
    c.segment((cx, R - 0.15), (cx, R - 0.5), color="ink", width=1.0)
    c.segment((cx, -R + 0.15), (cx, -R + 0.5), color="ink", width=1.0)
