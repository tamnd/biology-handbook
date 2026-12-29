"""M1, Chapter 13, fig:m1-13-thiamine-steps. One round of thiamine diphosphate in pyruvate decarboxylase, with the
electron pairs that move."""

from _m1_13 import RED, SUB, Mol, dots, inch, push, thiazole
from bhb.figlib import figure

PANELS = 6
AT = (0.42, 0.62)
CA = (0.94, 0.62)  # the middle carbon of pyruvate when it is joined to the ring


def ring(c, **kw):
    inch(c, 0.95)
    c.path([(0.0, 0.05), (1.66, 1.30)], color=None)
    x, y = AT
    m = thiazole(c, AT, extra=f"CM {x - 0.33},{y + 0.24}; R2:R' {x - 0.39},{y - 0.05}", rings="C4-CM C5-R2", **kw)
    return m


def pair(c, m):
    dots(c, m["C2"] + (0.055, 0.0), 0, color=RED)
    c.label(m["C2"] + (0.10, 0.10), "-", pos="center", color=RED)


@figure("m1-13-thiamine-steps", size=(5.29, 3.3), panels=PANELS, cols=3, share=True,
        alt="Six panels in two rows. Each shows a ring of five atoms with a sulfur S and a nitrogen N, dark. One:"
        " carbon 2 of the ring has an electron pair; the nitrogen is positive. Two: pyruvate, blue, has come to"
        " carbon 2; a red arrow goes from the pair to its middle carbon, and a second one lifts a pair of the"
        " double bond onto the oxygen. Three: the two are joined; a red arrow starts at the bond to the acid end"
        " and a second one ends at the nitrogen; carbon dioxide leaves. Four: the nitrogen is neutral with a lone"
        " pair, and there is a double bond between ring and carbon; red arrows lead the lone pair into the ring"
        " and a pair of the double bond to a proton. Five: the carbon has a hydrogen and an OH group; one red"
        " arrow leads the pair of the bond back to the ring, another makes a double bond to oxygen. Six:"
        " acetaldehyde has left and the ring has its pair again.")
def draw(one, two, three, four, five, six):
    m = ring(one)
    pair(one, m)
    one.text(m["C2"] + (0.22, 0.0), "carbon 2", pos="right", size="small", gap=1)
    one.caption = "ready"

    m = ring(two)
    pair(two, m)
    s = Mol(two, (0, 0), "C1 1.06,0.66; O1 1.06,0.94; C2:CH3 0.98,0.38; C3 1.30,0.62; O2 1.42,0.42; O3:O- 1.46,0.80",
            rings="C1=O1 C1-C2 C1-C3 C3=O2 C3-O3", b=1.0, base=SUB)
    push(two, m["C2"] + (0.09, -0.02), s["C1"] + (-0.035, -0.02), -0.05)
    push(two, (1.10, 0.77), (1.17, 0.94), -0.07)
    two.caption = "it attacks"

    m = ring(three)
    s = Mol(three, (0, 0), f"C0 {m['C2'][0]},{m['C2'][1]}; C1 {CA[0]},{CA[1]}; O1:OH {CA[0]},0.90; C2:CH3 {CA[0]},0.34;"
            " C3 1.22,0.62; O2 1.34,0.42; O3:O- 1.38,0.80", rings="C0-C1 C1-O1 C1-C2 C1-C3 C3=O2 C3-O3", b=1.0, base=SUB)
    push(three, (1.08, 0.59), (0.79, 0.59), -0.10)
    push(three, m.mid("C2", "N3") + (0.02, 0.02), m["N3"] + (0.09, -0.005), -0.05)
    three.caption = "carbon dioxide leaves"

    m = ring(four, plus=False, exo=True)
    dots(four, m["N3"] + (0.105, 0.03), 15, color=RED)
    s = Mol(four, (0, 0), f"C0 {m['C2'][0]},{m['C2'][1]}; C1 {CA[0]},{CA[1]}; O1:OH 1.06,0.86; C2:CH3 1.06,0.38",
            rings="C0=C1 C1-O1 C1-C2", b=1.0, base=SUB)
    four.label((1.44, 0.62), r"\mathrm{H^+}", pos="center")
    push(four, m["N3"] + (0.13, 0.0), m.mid("N3", "C2") + (0.03, 0.01), -0.05)
    push(four, (0.84, 0.59), (1.32, 0.59), 0.10)
    four.caption = "the pair comes back"

    m = ring(five)
    s = Mol(five, (0, 0), f"C0 {m['C2'][0]},{m['C2'][1]}; C1 {CA[0]},{CA[1]}; O1 {CA[0]},0.88; H2 1.26,0.95; H1 1.16,0.62;"
            f" C2:CH3 {CA[0]},0.34", rings="C0-C1 C1-O1 O1-H2 C1-H1 C1-C2", b=1.0, base=SUB)
    push(five, (0.80, 0.59), m["C2"] + (0.01, -0.05), -0.07)
    push(five, (1.14, 0.875), (0.975, 0.73), -0.07)
    five.caption = "the product lets go"

    m = ring(six)
    pair(six, m)
    Mol(six, (0, 0), "C1 1.18,0.72; O1 1.18,1.00; H1 1.36,0.62; C2:CH3 1.00,0.56", rings="C1=O1 C1-H1 C1-C2", b=1.0, base=SUB)
    six.arrow((1.40, 0.80), (1.60, 0.96), color="muted", width=1.0)
    six.caption = "free again"
