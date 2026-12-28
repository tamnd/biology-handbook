"""F3, Chapter 12, fig:f3-12-chapter-map. The five stops of the chapter, from the alpha carbon to the Claisen
condensation."""

from _f3_12 import beads
from _f3_kit import CODE, Mol, chapter_map, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-12-chapter-map",
    size=(5.02, 1.8),
    alt="A path with five stops, left to right. The alpha carbon, a carbonyl with the next carbon marked and"
    " one of its hydrogens coloured. The enol and the enolate, a carbon-to-carbon double bond with an O H,"
    " and the same with a negative charge shared with the oxygen. The aldol reaction, two carbons joined"
    " by a new bond with an O H on the far carbon. Cutting a sugar in two, a six-carbon chain breaking"
    " into two three-carbon pieces. The thioester and the Claisen condensation, a two-carbon unit with a"
    " carbonyl joined to a sulfur. The last stop is drawn in the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def alpha(p, color):
        m = Mol(
            p, (-0.05, 0.0), "C1 0,0; O1:O C1 90 =; C3 C1 210; C2 C1 330; H:H C2 30", b=0.17, width=1.1, hi="H C2-H"
        )
        p.circle(m["C2"], 0.04, fill="accent", color="accent")

    def forms(p, color):
        Mol(p, (-0.13, 0.04), "C1 0,0; O1:OH C1 90; C2 C1 210 =", b=0.16, width=1.1)
        Mol(p, (0.17, -0.12), "C1 0,0; O1:O- C1 90; C2 C1 210 =", b=0.16, width=1.1, hi="O1")

    def joins(p, color):
        Mol(p, (-0.17, -0.05), "C1 0,0; O1:O C1 90 =; C2 C1 330; C3 C2 30; O3:OH C3 90", b=0.17, width=1.1, hi="C2-C3")

    def cut(p, color):
        beads(p, -0.23, 0, 3, 0.085, 0.036)
        beads(p, 0.06, 0, 3, 0.085, 0.036)
        p.segment((0, 0.17), (0, -0.17), color="accent", width=1.3, dash="dashed")

    def thio(p, color):
        Mol(p, (0.0, -0.04), "C1 0,0; O1:O C1 90 =; S1:S C1 330; C2 C1 210", b=0.18, width=1.1, hi="S1 C1-S1")

    chapter_map(
        c,
        [
            ("The alpha|carbon", alpha),
            ("The enol and|the enolate", forms),
            ("The aldol|reaction", joins),
            ("Cutting a|sugar in two", cut),
            ("The thioester|and the|Claisen", thio),
        ],
        width=5.02,
        r=0.35,
    )
