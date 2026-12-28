"""F3, Chapter 14, fig:f3-14-hydride-transfer-strip. A hydride passes from an alcohol to the ring of NAD+."""

from _f3_14 import nicotinamide
from _f3_kit import CODE, Mol, card, f, inch, lines, push  # noqa: F401
from bhb.figlib import figure


@figure("f3-14-hydride-transfer-strip",
    size=(5.29, 2.6),
    alt="A strip of two frames joined by a reaction arrow. Frame one, the start: on the left a carbon"
    " carrying an O H above and an H at its right, labelled the alcohol, with a curved arrow running from"
    " this carbon-to-hydrogen bond across to the right; on the right a flat six-membered ring with a plus"
    " charge on its nitrogen and the carbon opposite marked delta plus, where the arrow ends, labelled N A"
    " D plus. Frame two, the product: on the left a carbon now double-bonded to oxygen, labelled the"
    " aldehyde, oxidised; on the right the ring now carrying an H at that carbon, labelled N A D H,"
    " reduced, and beside it a released proton, plus H plus. A caption reads one curved arrow carries the"
    " hydride from the alcohol to the ring: the carbon is oxidised and the ring reduced.")
def hydride_transfer_strip(c):
    inch(c)
    for x0, x1 in ((0, 2.46), (2.81, 5.26)):
        card(c, x0, -1.0, x1, 1.05)
    c.arrow((2.52, 0), (2.77, 0), width=1.2)
    m = Mol(c, (0.52, 0.12), "C:C 0,0; O:OH C 90; R1:R C 180; H1:H C 0; H2:H C 270", b=0.34, width=1.2, hi="H1 C-H1")
    n = nicotinamide(c, (1.55, 0.05), b=0.27)
    c.label(n["C4"] + (0.13, 0.08), r"\delta^{+}", pos="center", color="accent")
    push(c, m.mid("C", "H1", 0.5) + (0, 0.05), n["C4"] + (-0.07, 0.06), bend=0.17)
    c.text((0.52, -0.62), "the alcohol", pos="center")
    c.label((1.55, -0.82), f("NAD+"), pos="center")
    m = Mol(c, (3.25, 0.05), "C:C 0,0; O:O C 90 =; R1:R C 210; H2:H C 330", b=0.34, width=1.2, hi="C O C=O")
    n = nicotinamide(c, (4.35, 0.05), full=True, b=0.27)
    lines(c, (3.3, -0.44), "the aldehyde,|oxidised", pos="below", gap=0, color="accent")
    lines(c, (4.4, -0.62), "NADH,|reduced", pos="below", gap=0, color="dna")
    c.label((4.98, 0.75), r"+\,\mathrm{H}^{+}", pos="center", color="muted")
    lines(
        c,
        (2.64, -1.12),
        "one curved arrow carries the hydride from the alcohol to the ring:|the carbon is oxidised and the ring reduced",
        pos="below",
        gap=0,
        color="muted",
    )
