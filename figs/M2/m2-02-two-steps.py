"""M2, Chapter 2, fig:m2-02-two-steps (section 6). Glutamine from glutamate, with a phosphate as the go-between."""

from _m2_02 import Mol, coin, inch, push, say, w
from bhb.figlib import figure

PANELS = 3
W, H = w(0.97), 2.55
PW, PH = 1.70, 2.05
B = 0.25
CHAIN = "R:R 0,0; C1 R 30; C2 C1 -30; C C2 30; O1 C 90 =; "


@figure("m2-02-two-steps", size=(W, H), aspect="equal", panels=PANELS, cols=3,
        alt="Three panels with structures. In a, glutamate with its side chain carboxylate and a coin of ATP with three dots. In b, the side chain carries a phosphate "
            "through one of its oxygens, which is marked, and the coin has two dots: ADP. Ammonia comes toward the carbon with a curved arrow. In c, glutamine with an "
            "amide in the place of the oxygen, and a free phosphate that holds the marked oxygen.")
def two_steps(a, b, d):
    for c, words in ((a, "glutamate meets ATP"), (b, "it carries the phosphate"), (d, "glutamine is made")):
        c.view(0, PW, 0, PH)
        inch(c)
        c.caption = words
    at = (0.14, 1.22)

    def carbon(c, m):
        c.circle(m["C"], 0.045, fill="ink", color="ink", width=0.5)

    m = Mol(a, at, CHAIN + "O2:O- C -30", b=B, hi="O2")
    carbon(a, m)
    coin(a, (1.28, 0.50), n=3, r=0.15, word="below")
    push(a, m["O2"] + (0.03, -0.11), (1.24, 0.69), bend=0.06)

    m = Mol(b, at, CHAIN + "O2:O C -30; P O2 30; O3 P 90 =; O4:O- P 0; O5:O- P -60", b=B, hi="O2 P C-O2 O2-P")
    carbon(b, m)
    b.label((m["C"][0] - 0.10, 0.62), r"\mathrm{NH_{3}}", pos="center")
    push(b, (m["C"][0] - 0.08, 0.74), m["C"] + (0.0, -0.08), bend=-0.05)
    coin(b, (1.28, 0.50), n=2, r=0.15, word="below")

    m = Mol(d, at, CHAIN + "N:NH2 C -30", b=B)
    carbon(d, m)
    Mol(d, (0.46, 0.50), "P 0,0; O2:O- P 0; O3 P 90 =; O4:HO P 180; O5:O- P -90", b=B, hi="O2 P O2-P P-O2")
    coin(d, (1.28, 0.50), n=2, r=0.15, word="below")
