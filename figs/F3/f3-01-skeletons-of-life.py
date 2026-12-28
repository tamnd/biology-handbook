"""F3, Chapter 1, fig:f3-01-skeletons-of-life. Glucose, palmitate and alanine: a ring, a long chain and a short
frame, with their groups in the accent colour."""

from _f3_kit import CODE, Mol, f, frame, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-skeletons-of-life",
    size=(5.29, 2.0),
    alt="Three molecules drawn as skeletal structures in a row. On the left, glucose, a six-membered ring"
    " with five carbon atoms and one oxygen, with oxygen-hydrogen groups around the ring, labelled"
    " glucose, a ring of carbon. In the middle, palmitate, a long straight zigzag of sixteen carbon atoms"
    " ending in a carbon double-bonded to oxygen, labelled palmitate, a chain of carbon. On the right,"
    " alanine, a short frame: a carbon that carries a nitrogen group stands between a carbon double-bonded"
    " to oxygen and a third carbon at the free end, labelled alanine, a short frame. Under each, the count"
    " of carbon atoms is printed.")
def skeletons_of_life(c):
    inch(c)
    Mol(
        c,
        (0.62, 0.1),
        "C1 0.866,-0.5; O5 C1 90; C5 O5 150; C4 C5 -150; C3 C4 -90; C2 C3 -30; O1:OH C1 -30; O2:OH C2 -90;"
        "O3:HO C3 -150; O4:HO C4 150; C6 C5 90; O6:OH C6 30",
        "C2-C1",
        b=0.24,
        hi="O5 O1 O2 O3 O4 O6",
    )
    spec = "C1 0,0; O1 C1 90 =; O2:O- C1 -30"
    last = "C1"
    for i in range(2, 17):
        spec += f"; C{i} {last} {'150' if i % 2 else '-150'}"
        last = f"C{i}"
    Mol(c, (3.98, 0.05), spec, b=0.185, hi="O1 O2 C1=O1 C1-O2")
    Mol(
        c,
        (4.74, -0.02),
        "C2 0,0; C1 C2 30; O1 C1 90 =; O2:O- C1 -30; N:H3N+ C2 90; C3 C2 210",
        b=0.24,
        hi="N O1 O2 C1=O1 C1-O2 C2-N",
    )
    for x, name, note, n in (
        (0.62, "glucose", "a ring of carbon", 6),
        (2.75, "palmitate", "a chain of carbon", 16),
        (4.78, "alanine", "a short frame", 3),
    ):
        lines(c, (x, -0.68), f"{name}|{note}|{n} carbon atoms", pos="below", gap=0)
