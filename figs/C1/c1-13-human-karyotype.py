"""C1, Chapter 13, fig:human-karyotype. The 46 human chromosomes as 23 pairs, ordered by length: pairs 1 to 22, then
the sex pair X and Y. This layout is called a karyotype. Each chromosome is drawn as a joined X of two sister
chromatids, with a few darker bands. The relative lengths follow the published human ideogram, not a figure of a
paper. A drawing of our own, schematic; the pattern is to scale within the figure, but not to the real size of a cell."""

from bhb.figlib import figure

from _c1_13 import CHROMO, chromo_x

BAND = f"{CHROMO}!60!black"   # a darker band of the chromosome

CODE = "C1"

# Relative length of each chromosome, chromosome 1 set to 1.0 (human ideogram). X and Y last.
REL = {
    "1": 1.00, "2": 0.97, "3": 0.80, "4": 0.77, "5": 0.73, "6": 0.69, "7": 0.64, "8": 0.59,
    "9": 0.57, "10": 0.55, "11": 0.54, "12": 0.53, "13": 0.46, "14": 0.43, "15": 0.41, "16": 0.36,
    "17": 0.33, "18": 0.31, "19": 0.24, "20": 0.25, "21": 0.18, "22": 0.19, "X": 0.62, "Y": 0.23,
}
PAIRS = 23
assert 2 * (len(REL) - 2) + 2 == 46 and PAIRS == 23   # 22 autosome pairs make 44, plus X and Y, is 46 in 23 pairs

COLS = 8
HMAX = 1.3        # the half height of the longest chromosome


def one(c, cx, cy, rel):
    """One chromosome as a joined X at base (cx, cy), scaled by rel, with two darker bands."""
    h = HMAX * rel
    yc = cy + h
    chromo_x(c, (cx, yc), h=h, spread=0.1, color=CHROMO, width=2.0)
    for fr in (0.45, -0.25):
        c.segment((cx - 0.13, yc + fr * h), (cx + 0.13, yc + fr * h), color=BAND, width=2.4)


@figure("c1-13-human-karyotype", size=(4.77, 3.0),
        alt="Forty-six human chromosomes laid out as a karyotype: 23 pairs ordered by length. Pairs 1 to 22 run from "
            "the longest, pair 1, to the short pairs 21 and 22, then the sex pair X and Y. Each chromosome is drawn as "
            "a joined X of two sister chromatids with a few darker bands. The two members of each pair sit side by "
            "side and match in length, except the last pair, where X is long and Y is short.")
def human_karyotype(c):
    # 22 autosome pairs (two matched homologues each), then the sex pair: one long X and one short Y
    slots = [(str(i), REL[str(i)], REL[str(i)], str(i)) for i in range(1, 23)]
    slots.append(("XY", REL["X"], REL["Y"], "X  Y"))
    rowgap, colgap, pairgap = 3.3, 2.5, 0.42
    for i, (_, lrel, rrel, label) in enumerate(slots):
        col = i % COLS
        row = i // COLS
        x = col * colgap
        y = -row * rowgap
        one(c, x - pairgap, y, lrel)
        one(c, x + pairgap, y, rrel)
        c.text((x, y - 0.12), label, pos="below", color="muted", size="footnotesize")
