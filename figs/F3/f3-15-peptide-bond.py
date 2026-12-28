"""F3, Chapter 15, fig:f3-15-peptide-bond. Two amino acids join at an amide bond, and the backbone repeats it."""

from _f3_kit import CODE, Mol, f, inch  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-15-peptide-bond",
    size=(5.29, 3.6),
    alt="A reaction drawn from top to bottom. At the top, two amino acids side by side, each a central alpha"
    " carbon carrying an amino group N H 2, a carboxyl group C O O H, a hydrogen, and a side chain, R1 or"
    " R2. The O H of the first and the amino group of the second are coloured. The arrow down is labelled"
    " condensation, lose water, and the arrow up hydrolysis, add water. In the middle, the joined"
    " molecule, a dipeptide, with a water molecule beside it; the new carbon-to-nitrogen bond is coloured,"
    " a shaded plate lies behind the carbonyl and the nitrogen, and the label reads the peptide bond, an"
    " amide, flat and stiff. Below, a longer backbone is drawn: nitrogen, alpha carbon, carbonyl,"
    " repeated, with side chains R1, R2, R3 hanging off. A caption reads the backbone repeats and the side"
    " chains differ.")
def peptide_bond(c):
    inch(c)
    b = 0.3

    def acid(x, y, n, hi=""):
        return Mol(
            c,
            (x, y),
            f"N:H2N 0,0; CA:C N 0; R1:R{n} CA 90; H1:H CA 270; C1:C CA 0; O:O C1 90 =; O2:OH C1 0",
            b=b,
            width=1.2,
            hi=hi,
        )

    y = 1.33
    acid(1.15, y, 1, "O2 C1-O2")
    c.label((2.62, y), "+", pos="center", color="muted")
    acid(3.12, y, 2, "N")
    c.arrow((2.58, 0.87), (2.58, 0.52), width=1.1)
    c.arrow((2.68, 0.52), (2.68, 0.87), width=1.1)
    c.text((2.5, 0.69), "condensation: lose water", pos="left", gap=0, color="muted")
    c.text((2.76, 0.69), "hydrolysis: add water", pos="right", gap=0, color="muted")
    y = 0.05
    m = Mol(
        c,
        (1.3, y),
        "N1:H2N 0,0; CA:C N1 0; R1:R1 CA 90; H1:H CA 270; C1:C CA 0; O:O C1 90 =; N2:N C1 0; H2:H N2 270; CB:C N2 0; R2:R2 CB 90; H3:H CB 270; C3:C CB 0; O3:O C3 90 =; O4:OH C3 0",
        b=b,
        width=1.2,
        hi="C1-N2",
    )
    c.rounded_rect(
        m["C1"][0] - 0.12, y - 0.42, m["N2"][0] + 0.12, y + 0.42, 0.08, fill=tint("accent", 0.8), color=None, layer=BACK
    )
    c.label((3.95, y), r"+\;" + f("H2O"), pos="center", color="water")
    c.text(
        ((m["C1"][0] + m["N2"][0]) / 2, y - 0.55),
        "the peptide bond, an amide, flat and stiff",
        pos="center",
        color="accent",
    )
    y = -1.2
    places, links, n = [], [], 0
    for i in range(3):
        for name, word in ((f"N{i + 1}", "N"), (f"CA{i + 1}", ""), (f"C{i + 1}", "")):
            places.append(f"{name}{':' + word if word else ''} {0.95 * n:.3f},{0.27 if n % 2 else -0.27}")
            links.append(name)
            n += 1
    spec = "; ".join(places)
    for i in range(3):
        s = 90 if (3 * i) % 2 else 270
        spec += f"; H{i + 1}:H N{i + 1} {s} - 0.85"
        s = 90 if (3 * i + 1) % 2 else 270
        spec += f"; R{i + 1}:R{i + 1} CA{i + 1} {s}"
        s = 90 if (3 * i + 2) % 2 else 270
        spec += f"; O{i + 1}:O C{i + 1} {s} ="
    spec += "; C8 N1 150 - 0.8; C9 C3 30 - 0.8"
    m = Mol(
        c,
        (1.3, y),
        spec,
        " ".join(f"{p}-{q}" for p, q in zip(links, links[1:], strict=False)),
        b=b,
        width=1.2,
        hi="R1 R2 R3 C1-N2 C2-N3",
    )
    c.text((2.55, -1.8), "the backbone repeats and the side chains differ", pos="center", color="muted")
