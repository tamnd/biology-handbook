"""F3, Chapter 3, fig:f3-03-chapter-map. The six groups in the order of the chapter, each in its own colour."""

from _f3_03 import CO, COOH, NH, OH, PO, SH
from _f3_kit import CODE, chapter_map, f, inch, look  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-chapter-map", size=(5.02, 1.4),
        alt="A path with six stops, left to right, each a functional group in its own colour, drawn as a small"
            " formula with its name and an example. Hydroxyl, minus O H, blue, in alcohols and sugars. Carboxyl,"
            " minus C O O H, dark red, the acids of the body. Amino, minus N H 2, magenta, in amines and amino"
            " acids. Thiol, minus S H, olive, in cysteine and its bridges. Phosphate, minus O P O 3, orange, in"
            " ATP, DNA and RNA. Carbonyl, C double bond O, purple, in sugars and marked a look ahead to a later"
            " chapter.")
def draw_chapter_map(c):
    inch(c)
    def sign(formula):
        return lambda p, color: p.label((0, 0), formula, pos="center", color=color)

    chapter_map(c, [("Hydroxyl|alcohols|and sugars", sign(f("-OH")), OH),
                    ("Carboxyl|the acids|of the body", sign(f("-COOH")), COOH),
                    ("Amino|amines and|amino acids", sign(f("-NH2")), NH),
                    ("Thiol|cysteine and|its bridges", sign(f("-SH")), SH),
                    ("Phosphate|ATP, DNA|and RNA", sign(f("-OPO3")), PO),
                    ("Carbonyl|sugars,|a look ahead", sign(f("C=O")), CO)], width=5.15, r=0.33)
