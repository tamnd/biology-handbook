"""F3, Chapter 12, fig:f3-12-carbon-building. Acetyl-CoA builds a fatty acid at the left and starts the citric acid
cycle at the right."""

from _f3_12 import coa
from _f3_kit import CODE, Mol, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-carbon-building",
    size=(5.02, 3.5),
    alt="Two paths from a central acetyl-CoA, drawn as a two-carbon unit on a coenzyme A block. The path to"
    " the left is labelled build a fat: a chain of four carbons grows to six and to eight, two carbons"
    " each time, in a Claisen condensation, and a note reads again and again; at the end stands a long"
    " sixteen-carbon chain, palmitate. The path to the right is labelled burn the carbon: the two-carbon"
    " unit joins a four-carbon oxaloacetate by an aldol-type addition to make a six-carbon citrate, the"
    " first step of the citric acid cycle. A note reads one activated two-carbon unit, joined carbon to"
    " carbon, builds fats and feeds the citric acid cycle.")
def carbon_building(c):
    inch(c)
    b = 0.34
    m = Mol(
        c, (2.35, 1.15), "C1:C 0,0; O1:O C1 90 =; S1:S C1 330; C2:H3C C1 210", b=b, width=1.2, hi="C1 C2 O1 C1=O1 C1-C2"
    )
    coa(c, m["S1"])
    c.text((2.5, 0.72), "acetyl-CoA", pos="center")
    c.arrow((1.8, 0.95), (1.35, 0.62), color="accent", width=1.3)
    c.arrow((3.35, 0.95), (3.75, 0.62), color="accent", width=1.3)
    card(c, 0, -1.6, 2.48, 0.55)
    card(c, 2.6, -1.6, 4.98, 0.55)
    c.text((1.24, 0.41), "build a fat", pos="center", color="accent")
    c.text((3.81, 0.41), "burn the carbon", pos="center", color="accent")

    def zigzag(x, y, n, fresh, bb=0.155):
        spec = "C1 0,0" + "".join(f"; C{k + 1} C{k} {30 if k % 2 else -30}" for k in range(1, n))
        spec += "; O1:O C1 90 =" if n < 16 else "; O1:O C1 90 = 1.6; O2:O- C1 210 - 1.6"
        hi = " ".join(f"C{k}-C{k + 1}" for k in range(1, fresh + 1))
        return Mol(c, (x, y), spec, b=bb, width=1.2, hi=hi)

    for i, n in enumerate((4, 6, 8)):
        y = 0.1 - 0.4 * i
        Mol(
            c,
            (0.32, y - 0.02),
            "C1 0,0; O1:O C1 90 = 1.25; "
            + "; ".join(f"C{k + 1} C{k} {30 if k % 2 == 0 else -30}" for k in range(1, n)),
            b=0.155,
            width=1.2,
            hi="C1-C2",
        )
        if i:
            c.arrow((0.14, y + 0.33), (0.14, y + 0.05), color="muted", width=0.9)
    lines(c, (1.42, -0.2), "again and again,|two carbons|each time", pos="right", align="left", gap=0, color="muted")
    c.arrow((0.14, -0.77), (0.14, -1.03), color="muted", width=0.9)
    Mol(
        c,
        (0.33, -1.17),
        "C1 0,0; O1:O C1 90 = 1.25; O2:O- C1 210 - 1.4; "
        + "; ".join(f"C{k + 1} C{k} {30 if k % 2 == 0 else -30}" for k in range(1, 16)),
        b=0.148,
        width=1.2,
        hi="C1-C2",
    )
    c.text((1.24, -1.46), "palmitate, 16 C", pos="center")
    b = 0.27
    Mol(c, (3.42, -0.04), "C2:C 0,0; O2:O C2 90 =; C1:-OOC C2 210; C3 C2 330; C4:COO- C3 30", b=b, width=1.2)
    c.text((3.65, -0.36), "oxaloacetate, 4 C", pos="center")
    c.arrow((3.0, -0.45), (3.0, -0.72), width=1.0)
    c.text((3.07, -0.56), "add the two-carbon unit", pos="right", gap=0, color="muted")
    Mol(
        c,
        (3.78, -1.02),
        "C3:C 0,0; O3:OH C3 90; C6:COO- C3 270; C2 C3 330; C1:COO- C2 30; C4 C3 210; C5:-OOC C4 150",
        b=b,
        width=1.2,
        hi="C1 C1-C2 C2-C3",
    )
    c.text((3.25, -1.46), "citrate, 6 C", pos="center")
    lines(
        c,
        (2.5, -1.7),
        "one activated two-carbon unit, joined carbon to carbon,|builds fats and feeds the citric acid cycle",
        pos="below",
        gap=0,
        color="muted",
    )
