"""M1, Chapter 2, fig:m1-02-polar-and-odd. An amide in water, glycine, proline, and a disulfide bond."""

from _m1_02 import CODE, Mol, inch, say  # noqa: F401
from bhb.figlib import figure


@figure("m1-02-polar-and-odd",
    size=(5.3, 3.45),
    alt="Four panels. Panel a, asparagine: the side chain amide with three dashed hydrogen bonds, one from a water "
    "hydrogen to its oxygen and two from its N H 2 hydrogens to the oxygen atoms of two water molecules. Panel "
    "b, glycine: a residue with two hydrogens on the alpha carbon. Panel c, proline: a ring of five that holds "
    "both the alpha carbon and the nitrogen of the chain, so that the nitrogen has no hydrogen. Panel d, "
    "cysteine: two chains, each with a C H 2 and a sulfur atom, joined by a bond between the two sulfur atoms.")
def draw_polar_and_odd(c):
    inch(c)

    def bar(x, y, h=0.42):
        c.segment((x, y - h / 2), (x, y + h / 2), color="muted", width=4.0)

    right = 2.85
    # (a) asparagine among water molecules
    say(c, (0.0, 3.3), "(a)~asparagine in water", pos="right", gap=0)
    y = 2.88
    bar(0.3, y - 0.15)
    say(c, (0.3, y + 0.1), "chain", pos="above", gap=0, color="muted")
    Mol(
        c,
        (0.3, y - 0.15),
        "C0 0,0; CB C0 30; CG CB -30; O1 CG 30 =; N1 CG 270; HA:H N1 210; HB:H N1 330;"
        "HW:H O1 20 ~ 1.25; OW:O HW 20; HV:H OW -52;"
        "OX:O HA 210 ~ 1.25; HX:H OX 158; HY:H OX 262; OZ:O HB 330 ~ 1.25; HZ:H OZ 278; HU:H OZ 22",
        b=0.29,
        hi="O1~HW HA~OX HB~OZ",
    )
    # (b) glycine
    say(c, (right, 3.3), "(b)~glycine in a chain", pos="right", gap=0)
    m = Mol(
        c,
        (right + 0.45, 2.4),
        "C9 0,0; N1 C9 -30; HN:H N1 270; CA N1 30; HA:H CA 60; HB:H CA 120; C1 CA -30; O1 C1 270 =; C2 C1 30",
        b=0.36,
        hi="HA HB CA-HA CA-HB",
    )
    c.label(m["C9"], r"\cdots", pos="left", gap=1)
    c.label(m["C2"], r"\cdots", pos="right", gap=1)
    # (c) proline
    say(c, (0.0, 1.5), "(c)~proline in a chain", pos="right", gap=0)
    m = Mol(
        c,
        (0.95, 0.62),
        "N1 0,0; CA N1 0; CD N1 108; CB CA 72; CG CB 144; C9 N1 234; O9 C9 294 =; C8 C9 174;"
        "C1 CA 306; O1 C1 246 =; C2 C1 6",
        b=0.34,
        hi="N1 N1-CD CD-CG CG-CB CB-CA",
    )
    c.segment(m["CG"], m["CD"], color="accent", width=0.9)
    c.label(m["C8"], r"\cdots", pos="left", gap=1)
    c.label(m["C2"], r"\cdots", pos="right", gap=1)
    say(c, m["N1"] + (-0.12, 0.05), "no H here", pos="left", gap=0, color="accent")
    # (d) two cysteines
    say(c, (right, 1.5), "(d)~two cysteines joined", pos="right", gap=0)
    y = 0.75
    m = Mol(c, (right + 0.3, y), "C0 0,0; CB:CH2 C0 0; SG:S CB 30; SH:S SG -30; CD:CH2 SH 30; C9 CD 0", b=0.42,
            hi="SG SH SG-SH")
    for n in ("C0", "C9"):
        bar(m[n][0], m[n][1], 0.6)
        say(c, (m[n][0], m[n][1] - 0.33), "chain", pos="below", gap=0, color="muted")
