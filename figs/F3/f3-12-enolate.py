"""F3, Chapter 12, fig:f3-12-enolate. The two resonance structures of an enolate, and the blend of both."""

import numpy as np
from _f3_kit import CODE, Mol, both, dots, inch, lines, patch, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-enolate",
    size=(5.02, 3.4),
    alt="The enolate drawn as two resonance structures joined by a double-headed resonance arrow, inside"
    " square brackets. On the left, the carbanion structure: a carbonyl carbon still double-bonded to"
    " oxygen, with the alpha carbon carrying a lone pair and a negative charge, marked in the accent"
    " colour. On the right, the oxyanion structure: a carbon-to-carbon double bond with the oxygen"
    " carrying three lone pairs and the negative charge. A curved arrow on the left structure shows the"
    " carbon lone pair sliding into the carbon-to-carbon bond and the carbonyl double bond lifting onto"
    " the oxygen, giving the right structure. Below, a single blended drawing with two part double bonds,"
    " tinted, shows the charge spread over both the alpha carbon and the oxygen, with the oxygen labelled"
    " most of the charge and the alpha carbon labelled the nucleophile. A note reads the charge sits"
    " mostly on the oxygen, but the carbon is the nucleophile.")
def enolate(c):
    inch(c)
    b = 0.44
    y0, y1 = -0.62, 0.78
    for x, s in ((0.1, 1), (4.95, -1)):
        c.polyline([(x + 0.1 * s, y0), (x, y0), (x, y1), (x + 0.1 * s, y1)], width=1.2)
    m = Mol(
        c,
        (1.3, 0.05),
        "C1:C 0,0; O1:O C1 90 =; R1:R C1 330; C2:C C1 210; H1:H C2 180; H2:H C2 270",
        b=b,
        width=1.2,
        hi="C2",
    )
    q = m.lone("C2", 100, color="accent")
    c.label(m["C2"] + (-0.14, 0.13), "-", pos="center", color="accent")
    push(c, q + (0.03, 0.05), m.mid("C2", "C1", 0.55) + (-0.02, 0.05), bend=-0.1)
    push(c, m.mid("C1", "O1", 0.5) + (0.05, 0), m["O1"] + (0.11, -0.02), bend=-0.14)
    c.arrow((2.25, 0.05), (2.8, 0.05), both=True, width=1.1)
    m = Mol(
        c,
        (3.85, 0.05),
        "C1:C 0,0; O1:O- C1 90; R1:R C1 330; C2:C C1 210 =; H1:H C2 150; H2:H C2 270",
        b=b,
        width=1.2,
        hi="O1",
    )
    m.lone("O1", 90, 180, color="accent")
    dots(c, m["O1"] + (0.17, -0.01), 0, "accent")
    y = -1.45
    m = Mol(
        c,
        (1.5, y),
        "C1:C 0,0; O1:O C1 90; R1:R C1 330; C2:C C1 210; H1:H C2 150; H2:H C2 270",
        b=b,
        width=1.2,
        hi="O1 C2",
    )
    m.patch("O1 C1 C2", "accent", k=0.85, r=0.12)
    c.segment(m["C1"] + (0.05, 0.1), m["O1"] + (0.05, -0.1), dash="dashed", width=1.1)
    d = np.array([0.5, -0.866]) * 0.05
    c.segment(m.mid("C2", "C1", 0.25) + d, m.mid("C2", "C1", 0.75) + d, dash="dashed", width=1.1)
    c.label(m["O1"] + (0.2, 0.05), r"\delta^{-}", pos="center", color="accent")
    c.label(m["C2"] + (-0.03, 0.2), r"\delta^{-}", pos="center", color="accent")
    lines(c, (2.6, y + 0.42), "most of the charge", pos="right", gap=0)
    c.segment((2.55, y + 0.42), m["O1"] + (0.3, -0.02), color="muted", width=0.8)
    c.text((2.6, y - 0.3), "the nucleophile", pos="right", gap=0, color="accent")
    c.spline([(2.55, y - 0.32), (1.9, y - 0.5), m["C2"] + (0.1, -0.08)], color="accent", width=0.9)
    c.text(
        (2.55, y - 0.9),
        "the charge sits mostly on the oxygen, but the carbon is the nucleophile",
        pos="center",
        color="muted",
    )
