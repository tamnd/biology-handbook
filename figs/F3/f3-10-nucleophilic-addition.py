"""F3, Chapter 10, fig:f3-10-nucleophilic-addition. The nucleophile adds to the carbon, the pair of the double bond goes
to the oxygen, then a proton."""

from _f3_kit import CODE, Mol, dots, f, go, inch, push  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-10-nucleophilic-addition", size=(5.29, 2.6),
        alt="A nucleophilic addition drawn left to right in three stages. On the left, a carbonyl group: a flat"
            " carbon marked delta plus joined to an oxygen marked delta minus with two lone pairs. A nucleophile"
            " drawn as Nu with a lone pair approaches the carbon from above. Two curved arrows are drawn: one from"
            " the nucleophile lone pair to the carbon, and one from the carbon-to-oxygen double bond up onto the"
            " oxygen. In the middle, the product of the two arrows: a tetrahedral carbon now carrying the"
            " nucleophile and a single bond to an oxygen that has a full negative charge and three lone pairs, an"
            " alkoxide. On the right, after the oxygen takes a proton, the neutral product: the tetrahedral carbon"
            " carrying the nucleophile and an O H group. A note reads the nucleophile adds to the carbon; the"
            " oxygen takes the pair, then a proton.")
def nucleophilic_addition(c):
    inch(c)
    b = 0.44
    m = Mol(c, (0.55, 0), "C:C 0,0; O:O C 0 =; C1 C 218 >; C2 C 165 /", b=b, width=1.2)
    c.circle(m["C"], 0.105, color=None, fill=tint("accent", 0.72), width=0, layer=BACK)
    c.circle(m["O"], 0.105, color=None, fill=tint("dna", 0.72), width=0, layer=BACK)
    m.lone("O", 30, -60, color="dna")
    c.label(m["C"] + (0.07, -0.18), r"\delta^{+}", pos="center", color="accent")
    c.label(m["O"] + (0.24, -0.04), r"\delta^{-}", pos="center", color="dna")
    n = Mol(c, (0.38, 0.82), "N:Nu- 0,0", base="dna")
    q = n.lone("N", -80, color="accent")
    push(c, q + (0.01, -0.05), m["C"] + (-0.02, 0.12), bend=-0.07)
    push(c, m.mid("C", "O", 0.5) + (0, 0.05), m["O"] + (-0.03, 0.12), bend=0.14)
    c.text((0.75, -0.62), "a flat carbon", pos="center")
    go(c, 1.5, 1.9, 0)
    m = Mol(c, (2.55, 0), "C:C 0,0; N:Nu C 98; O:O- C -8; C1 C 228 >; C2 C 192 /", b=b, width=1.2, hi="N C-N")
    m.lone("O", 82, -98, color="dna")
    dots(c, m["O"] + (0.17, -0.05), -8, "dna")
    c.text((2.6, -0.62), "an alkoxide", pos="center", color="accent")
    go(c, 3.42, 3.95, 0, over="$" + f("+H+") + "$", under="take a|proton")
    m = Mol(c, (4.55, 0), "C:C 0,0; N:Nu C 98; O:OH C -8; C1 C 228 >; C2 C 192 /", b=b, width=1.2, hi="N C-N")
    m.lone("O", 82, -98, color="dna")
    c.text((4.6, -0.62), "a tetrahedral carbon", pos="center")
    c.text((2.6, -1.0), "the nucleophile adds to the carbon; the oxygen takes the pair, then a proton", pos="center", color="muted")
