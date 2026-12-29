"""M2, Chapter 12, fig:m2-12-four-stages. The carbon skeletons on the way to cholesterol, with the number of carbon atoms."""

from _m2_12 import Mol, cholesterol, inch, lines
from bhb.figlib import figure

B = 0.115
DOUBLE = {2, 6, 10, 14, 18, 22}
METHYL = {2: 1, 6: 1, 10: 1, 15: 1, 19: 1, 23: 1}


def terpene(c, at, n, double=DOUBLE, hot=True, **kw):
    """A chain of n carbon atoms in zigzag with a methyl group on the second of each four: five-carbon units, every other one
    in colour."""
    spec, lit = ["C1 0,0"], []
    for k in range(1, n):
        up = 30 if k % 2 else -30
        spec.append(f"C{k + 1} C{k} {up}{' =' if k in double else ''}")
        if hot and ((k - 1) // 4) % 2 == 0 and k % 4:
            lit.append(f"C{k}{'=' if k in double else '-'}C{k + 1}")
    for k in METHYL:
        if k <= n and (k + 1 <= n):
            spec.append(f"C{100 + k} C{k} {90 if k % 2 == 0 else -90}")
            if hot and ((k - 1) // 4) % 2 == 0:
                lit.append(f"C{k}-C{100 + k}")
    return Mol(c, at, "; ".join(spec), b=B, hi=" ".join(lit), bare=True, width=1.3, **kw)


def count(c, p, n):
    c.circle(p, 0.125, n=32, fill="ink", color="ink", width=0.5)
    c.label(p, str(n), pos="center", color="white")


def stage(c, p, n, words):
    c.text(p, r"\textbf{" + str(n) + "}", pos="right", color="muted")
    c.text((p[0] + 0.12, p[1]), words, pos="right", color="muted")


@figure(
    "m2-12-four-stages",
    size=(5.3, 3.6),
    alt=(
        "Carbon skeletons as sticks, each with its number of carbon atoms in a black disc. Stage 1: three pieces of 2 give 6."
        " Stage 2: 6 gives 5, and one carbon leaves as carbon dioxide. Stage 3: 5 and 5 give 10, 10 and 5 give 15, and two of"
        " 15 give a chain of 30, in which every other unit of five is in colour. Stage 4: the chain folds to four rings, three"
        " carbon atoms leave, and cholesterol has 27."
    ))
def stages(c):
    inch(c)
    stage(c, (0, 3.32), 1, "three twos give a six")
    for k in range(3):
        Mol(c, (0.1 + 0.2 * k, 2.88), "C1 0,0; C2 C1 30", b=B, bare=True, width=1.3)
    count(c, (0.36, 2.62), 2)
    c.arrow((0.78, 2.92), (1.2, 2.92), width=1.1)
    Mol(c, (1.36, 2.88), "C1 0,0; C2 C1 30; C3 C2 -30; C4 C3 30; C5 C4 -30; C6 C3 -90", b=B, bare=True, width=1.3)
    count(c, (1.56, 2.55), 6)
    stage(c, (2.25, 3.32), 2, "one carbon leaves")
    c.arrow((2.25, 2.92), (3.0, 2.92), width=1.1)
    c.label((2.62, 3.05), r"\mathrm{CO_{2}}", pos="center", color="muted")
    terpene(c, (3.2, 2.88), 4, {1})
    count(c, (3.36, 2.62), 5)
    stage(c, (0, 2.2), 3, "units of five join")
    terpene(c, (0.1, 1.78), 8)
    count(c, (0.45, 1.52), 10)
    c.arrow((1.0, 1.83), (1.35, 1.83), width=1.1)
    terpene(c, (1.5, 1.78), 12)
    count(c, (2.05, 1.52), 15)
    lines(c, (3.1, 1.97), "two of them", color="muted")
    c.path([(2.72, 1.83), (3.2, 1.83), (3.2, 0.95), (2.72, 0.95)], width=1.1, arrow="->")
    terpene(c, (0.1, 0.92), 24)
    count(c, (1.25, 0.62), 30)
    stage(c, (0, 0.1), 4, "the chain folds to rings, three carbons leave")
    c.arrow((2.72, 0.76), (3.45, 0.42), width=1.1)
    cholesterol(c, (4.2, 0.62), b=0.145, width=1.1)
    count(c, (4.85, 0.18), 27)
