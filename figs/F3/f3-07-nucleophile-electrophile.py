"""F3, Chapter 7, fig:f3-07-nucleophile-electrophile. The arrow runs from the electron-rich nucleophile to the electron-
poor electrophile."""

from _f3_kit import CODE, Mol, ball, dots, f, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-nucleophile-electrophile", size=(5.29, 2.7),
        alt="A central picture and two galleries. In the centre, an atom with a lone pair, marked rich and"
            " labelled nucleophile, sends a curved arrow to an atom marked with a part positive charge, labelled"
            " electrophile; the caption reads the arrow runs from rich to poor. On the left, a gallery of"
            " nucleophiles that a cell uses: hydroxide O H minus, the oxygen of water with its lone pairs, the"
            " nitrogen lone pair of an amine, and a thiolate sulfur S minus. On the right, a gallery of"
            " electrophiles: the carbon of a carbonyl group, drawn with a part positive charge because the oxygen"
            " pulls the double-bond electrons, a proton H plus, and a carbon that carries a leaving group.")
def nucleophile_electrophile(c):
    inch(c)
    c.text((0.75, 1.2), "nucleophiles", pos="center", color="dna")
    c.text((4.55, 1.2), "electrophiles", pos="center", color="accent")
    b = 0.34
    for y, spec, atom, angles, name in ((0.8, "O:HO- 0,0", "O", (90, 270), "hydroxide"), (0.3, "O:H2O 0,0", "O", (60, 300), "water"),
                                        (-0.2, "R 0,0; N:NH2 R 0", "N", (90,), "amine"), (-0.7, "R 0,0; S:S- R 0", "S", (90, 270), "thiolate")):
        m = Mol(c, (0.42 - (0.34 if spec[0] == "R" else 0), y), spec, b=b, width=1.2)
        m.lone(atom, *angles, color="dna")
        c.text((0.85, y), name, pos="right")
    m = Mol(c, (4.0, 0.62), "C:C 0,0; O C 0 =; A:R C 135; B:R C -135", b=b, width=1.2)
    c.label(m["C"] + (0.02, 0.09), r"\delta^{+}", pos="above", color="accent", gap=0)
    c.text((4.6, 0.62), "carbonyl", pos="right")
    c.label((4.1, 0.0), f("H+"), pos="center", color="accent")
    c.text((4.6, 0.0), "proton", pos="right")
    m = Mol(c, (4.0, -0.62), "C:C 0,0; X C 0; A:R C 135; B:R C -135", b=b, width=1.2)
    c.label(m["C"] + (0.02, 0.09), r"\delta^{+}", pos="above", color="accent", gap=0)
    lines(c, (4.6, -0.62), "a group|can leave", pos="right", align="left", gap=0)
    ball(c, (2.1, 0.1), 0.17, "Nu", fill="dna", k=0.75)
    dots(c, (2.1, 0.33), 90, "accent")
    ball(c, (3.0, 0.1), 0.17, "E", fill="accent", k=0.8)
    c.label((3.0, 0.29), r"\delta^{+}", pos="above", color="accent", gap=0)
    push(c, (2.14, 0.39), (2.86, 0.24), bend=0.15, width=1.4)
    c.text((2.1, -0.2), "rich", pos="center", color="dna")
    c.text((3.0, -0.2), "poor", pos="center", color="accent")
    lines(c, (2.55, -0.45), "the arrow runs|from rich to poor", pos="below", gap=0)
