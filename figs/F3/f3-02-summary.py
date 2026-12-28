"""F3, Chapter 2, fig:f3-02-summary. Ethanol in five drawings, with fewer letters and more of the shape to the right."""

from _f3_kit import CODE, Mol, Part, ball, chem, inch  # noqa: F401
from bhb.figlib import figure, mol


@figure("f3-02-summary", size=(5.29, 1.9),
        alt="Ethanol drawn five ways in a row under a long arrow pointing right, labelled fewer letters, more of"
            " the shape. Left to right: the molecular formula C2 H6 O, labelled molecular; the condensed formula"
            " CH3 CH2 OH, labelled condensed; a short skeletal zigzag ending in O H, labelled skeletal; a"
            " ball-and-stick model of grey and red balls on rods, labelled ball and stick; and a space-filling"
            " model, a solid blob with a red oxygen patch, labelled space-filling.")
def summary(c):
    inch(c)
    s = 1700
    c.arrow((0.05, 0.78), (5.2, 0.78), color="muted", width=1.2)
    c.text((2.62, 0.83), "fewer letters, more of the shape", pos="above")
    chem(c, (0.45, 0), "C2H6O")
    chem(c, (1.42, 0), "CH3CH2OH")
    Mol(c, (2.2, -0.08), "C1 0,0; C2 C1 30; O:OH C2 -30", b=0.3, hi="O C2-O", width=1.2)
    mol.balls(Part(c, (3.6, 0), s), "ethanol", sticks=True)
    mol.balls(Part(c, (4.75, 0), s), "ethanol")
    for x, words in ((0.45, "molecular"), (1.42, "condensed"), (2.5, "skeletal"), (3.6, "ball and stick"),
                     (4.75, "space-filling")):
        c.text((x, -0.68), words, color="muted")
