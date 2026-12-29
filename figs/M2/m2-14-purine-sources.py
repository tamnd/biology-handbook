"""M2, Chapter 14, fig:m2-14-purine-sources. The source of each atom of the two kinds of ring."""

from _m2_14 import PYRIMIDINE, PYRIMIDINE_BONDS, inch, lines, ring
from bhb.figlib import figure, tint

GLY, FOR, GLN, ASP, CO2 = (f"series{k}" for k in range(1, 6))
PUR = {"C4": GLY, "C5": GLY, "N7": GLY, "C2": FOR, "C8": FOR, "N3": GLN, "N9": GLN, "N1": ASP, "C6": CO2}
PYR = {"N1": ASP, "C4": ASP, "C5": ASP, "C6": ASP, "N3": GLN, "C2": CO2}


def tones(d):
    return {n: (tint(t, 0.72), t, "ink") for n, t in d.items()}


@figure(
    "m2-14-purine-sources",
    size=(5.3, 3.0),
    alt=(
        "Two rings of discs with the letter and number of each atom. In the purine, C4, C5 and N7 come from glycine, C2 and C8"
        " from formate, N3 and N9 from glutamine, N1 from aspartate and C6 from carbon dioxide. In the pyrimidine, N1, C4, C5"
        " and C6 come from aspartate, N3 from glutamine and C2 from bicarbonate."
    ))
def sources(c):
    inch(c)
    b, r = 0.44, 0.155
    p = ring(c, (1.45, 0), b, tones(PUR), r=r)
    q = ring(c, (4.35, 0), b, tones(PYR), r=r, plan=PYRIMIDINE, bonds=PYRIMIDINE_BONDS)
    c.text((p["C6"][0], p["C6"][1] + 0.33), "carbon dioxide", color=CO2)
    c.text((p["N1"][0] - 0.12, p["N1"][1] + 0.31), "aspartate", color=ASP)
    c.text((p["C2"][0] - 0.05, p["C2"][1] - 0.31), "formate", color=FOR)
    c.text((p["N3"][0] + 0.1, p["N3"][1] - 0.33), "glutamine", color=GLN)
    c.text((p["N9"][0] + 0.12, p["N9"][1] - 0.31), "glutamine", color=GLN)
    c.text((p["C8"][0] + 0.2, p["C8"][1]), "formate", pos="right", color=FOR)
    c.text((p["N7"][0] + 0.12, p["N7"][1] + 0.31), "glycine", color=GLY)
    c.text((q["C2"][0] - 0.1, q["C2"][1] - 0.31), "bicarbonate", color=CO2)
    c.text((q["N3"][0] - 0.05, q["N3"][1] + 0.31), "glutamine", color=GLN)
    c.text((q["C5"][0] + 0.1, q["C5"][1] + 0.31), "aspartate", color=ASP)
    for at, words in ((1.45, "a purine"), (4.35, "a pyrimidine")):
        lines(c, (at, -1.12), r"\textbf{" + words + "}")
