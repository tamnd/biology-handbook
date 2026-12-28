"""F3, Chapter 4, fig:f3-04-chapter-map. The five stops of the chapter: turning, butane, the chair, the cis bond,
packing."""

from _f3_04 import drop, ice, newman
from _f3_kit import CODE, Mol, chair, chapter_map, hill, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-chapter-map",
    size=(4.75, 1.4),
    alt="A path with five stops, left to right, each with a small icon. The turning chain, with two linked"
    " circles. Butane and its energy curve, with a wavy curve that dips and rises. The chair of glucose,"
    " with a folded six-ring. The kink of a cis double bond, with a bent line. Why fat bends, with a drop"
    " and a block.")
def draw_chapter_map(c):
    inch(c)

    def turning(p, color):
        newman(p, (0, 0), (90, 210, 330), (30, 150, 270), r=0.13, far=0.24, color=color)

    def wave(p, color):
        hill(p, [-0.24, -0.16, -0.08, 0, 0.08, 0.16, 0.24], [0.13, -0.05, 0.1, -0.13, 0.1, -0.05, 0.13], color=color)

    def ring(p, color):
        p.polygon([0.23 * r for r in chair()[0]], color=color, width=1.2)

    def bent(p, color):
        Mol(p, (-0.235, -0.04), "C1 0,0; C2 C1 -10; C3 C2 50; C4 C3 0 =; C5 C4 -50; C6 C5 10", b=0.115, base=color)

    def fat(p, color):
        ice(p, (-0.13, -0.02), 0.17)
        drop(p, (0.15, -0.04), 0.075)

    chapter_map(
        c,
        [
            ("The turning|chain", turning),
            ("Butane and its|energy curve", wave),
            ("The chair|of glucose", ring),
            ("The kink of a|cis double bond", bent),
            ("Why fat|bends", fat),
        ],
        width=4.75,
        r=0.34,
    )
