"""M1, Chapter 14, fig:m1-14-look-alike. Succinate loses two hydrogens in the active site and becomes fumarate; malonate
fits into the same place and has nothing to lose there. The pocket is a sketch; the structures are complete."""

from _m1_14 import ENZ, INH, SUB, Mol, inch, lines
from bhb.figlib import figure, tint

B = 0.25


def pocket(c, x, y, half):
    """A cleft that is open to the top, with a positive place at each end."""
    p = [(-half - 0.24, 0.52), (-half, 0.52), (-half + 0.03, -0.42), (half - 0.03, -0.42), (half, 0.52),
         (half + 0.24, 0.52), (half + 0.24, -0.66), (-half - 0.24, -0.66)]
    c.polygon([(x + u, y + v) for u, v in p], fill=tint(ENZ, 0.78), color=ENZ, width=0.9)
    for s in (-1, 1):
        c.circle((x + s * (half + 0.12), y), 0.085, fill=tint("series3", 0.5), color=ENZ, width=0.7)
        c.label((x + s * (half + 0.12), y), "+", pos="center")


def succinate(c, x, y, hi=""):
    q = 0.75 * B * 3**0.5
    return Mol(c, (x - q, y - B / 4),
               "C1 0,0; O1:O C1 150 =; O2:O- C1 270; C2 C1 30; C3 C2 -30; C4 C3 30; O3:O C4 -30 =; O4:O- C4 90; "
               "H1:H C2 60; H2:H C2 120; H3:H C3 240; H4:H C3 300",
               b=B, hi=hi, base=SUB, side={"O2": "", "O4": ""})


@figure("m1-14-look-alike", size=(5.29, 2.45),
        alt="Two panels. Panel a: succinate, a chain of four carbons with a carboxylate at each end, lies in a plum pocket"
            " with a plus sign at each end. One hydrogen of each middle carbon is red. An arrow leads to fumarate outside"
            " the pocket, with a double bond between the middle carbons and one hydrogen on each. Panel b: malonate, with"
            " one carbon between its two carboxylates, lies in the same pocket. No arrow leads on.")
def draw(c):
    inch(c)
    x, y = 0.95, 1.10
    pocket(c, x, y, 0.70)
    succinate(c, x, y, hi="H2 C2-H2 H4 C3-H4")
    c.arrow((1.95, y), (2.27, y), color="ink", width=1.0)
    lines(c, (2.10, y + 0.08), r"$-2\,\mathrm{H}$", pos="above", gap=0)
    xf = 2.95
    q = 0.75 * B * 3**0.5
    Mol(c, (xf - q, y - B / 4), "C1 0,0; O1:O C1 150 =; O2:O- C1 270; C2 C1 30; C3 C2 -30 =; C4 C3 30; O3:O C4 -30 =; "
        "O4:O- C4 90; H1:H C2 90; H3:H C3 270", b=B, base=SUB)
    lines(c, (x, 0.25), "succinate|in the active site", pos="below")
    lines(c, (xf, 0.25), "fumarate|leaves", pos="below")
    xm = 4.46
    pocket(c, xm, y, 0.60)
    r = 0.5 * B * 3**0.5
    Mol(c, (xm - r, y - B / 4), "C1 0,0; O1:O C1 150 =; O2:O- C1 270; C2 C1 30; C3 C2 -30; O3:O C3 30 =; O4:O- C3 270; "
        "H1:H C2 60; H2:H C2 120", b=B, base=INH)
    lines(c, (xm, 0.25), "malonate|in the same place", pos="below")
    lines(c, (1.85, -0.30), "(a) the substrate reacts", pos="center")
    lines(c, (xm, -0.30), "(b) the look-alike sits", pos="center")
