"""F7, Chapter 8, fig:f7-08-dna-and-protein. (a) Spectra for one gram; (b) the ratio against the share of protein."""

import numpy as np
from _f7_08 import CODE, Chart, inch, say  # noqa: F401
from bhb.figlib import figure

# wavelength (nm), DNA and lysozyme in L/(g cm), computed from the spectra of the free parts (PhotochemCAD): the four
# letters in equal numbers, set to 20 at 260 nm, and 6 Trp, 3 Tyr and 3 Phe for 14,305 g of lysozyme
SPECTRA = [
    (240, 13.2, 0.83), (244, 14.3, 0.82), (248, 15.7, 0.93), (252, 17.2, 1.14), (256, 18.5, 1.41), (260, 20.0, 1.74),
    (264, 20.4, 2.09), (268, 19.9, 2.35), (272, 17.5, 2.52), (276, 14.2, 2.58), (280, 11.1, 2.57), (284, 7.9, 2.15),
    (288, 5.2, 1.97), (292, 3.3, 1.12), (296, 2.1, 0.53), (300, 1.1, 0.22), (304, 0.6, 0.09), (308, 0.4, 0.04),
    (312, 0.3, 0.02), (316, 0.2, 0.01), (320, 0.2, 0.01)]
# percent of protein by mass, and the ratio measured (salmon sperm DNA with bovine serum albumin, five readings each)
MEASURED = [(0, 1.94), (42.9, 1.89), (60.0, 1.84), (71.4, 1.74), (83.3, 1.60), (90.0, 1.45), (92.9, 1.34), (95.2, 1.21), (98.4, 0.89)]


def ratio(p):
    return (0.57 * p + 20 * (1 - p)) / (1.00 * p + 10 * (1 - p))


@figure(
    "f7-08-dna-and-protein",
    size=(5.29, 3.0),
    alt=(
        "Panel a: a chart of the absorption of one gram in a litre against the wavelength from 240 to 320 nanometres. "
        "The curve of DNA has its top of 20 near 262 and is at 11 at 280. The curve of a protein is about ten times "
        "lower, with its top of 2.6 near 278. Thin lines mark 260 and 280. Panel b: the ratio of 260 to 280 against "
        "the percentage of protein. The curve starts at 2.0, stays above 1.6 up to 75 percent, and then falls steeply "
        "to 0.57. Nine measured points lie near it."
    ))
def dna_and_protein(c):
    inch(c)
    w, dna, pro = np.array(SPECTRA).T
    g = Chart(c, (0.32, 0.5), 2.0, 1.95, (240, 320), (0, 22))
    for x in (260, 280):
        c.segment(g(x, 0), g(x, 22), color="muted", width=0.7, dash="dashed")
    g.axes((240, 260, 280, 300, 320), (0, 5, 10, 15, 20), "wavelength (nm)", "")
    g.curve(w, dna, color="series1", width=1.5)
    g.curve(w, pro, color="series2", width=1.5, dash="dashed")
    say(c, *g(281, 15), "DNA", pos="right", color="series1")
    say(c, *g(295, 3.9), "protein", pos="right", color="series2")
    c.text((0.32, 2.62), r"(a)~absorption per gram", pos="right")
    k = Chart(c, (3.1, 0.5), 2.0, 1.95, (0, 100), (0, 2.2))
    k.axes((0, 25, 50, 75, 100), (0, 0.5, 1, 1.5, 2), r"protein (\% of the mass)", "")
    p = np.linspace(0, 1, 120)
    k.curve(100 * p, ratio(p), color="ink", width=1.3)
    for x, y in MEASURED:
        c.point(k(x, y), color="series5", r=2.3)
    c.text((3.1, 2.62), r"(b)~ratio 260/280", pos="right")
