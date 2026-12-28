"""F3, Chapter 7, fig:f3-07-chapter-map. The six stops of the chapter, from one curved arrow to a whole mechanism."""

from _f3_07 import two_peaks
from _f3_kit import CODE, Part, both, chapter_map, dots, inch, push, tick  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-chapter-map",
    size=(5.02, 1.7),
    alt="A path with six stops, left to right. The arrow that follows the electrons, a single curved arrow."
    " The nucleophile and the electrophile, a full dot meeting an empty circle. A bond made and a bond"
    " broken, one arrow forming a bond and one breaking a bond. Three arrows, three meanings, a curved"
    " arrow above a double-headed arrow above a pair of equilibrium half-arrows. Rules that forbid a wrong"
    " arrow, a tick beside a cross. Reading a mechanism, two linked steps with a dip between them. The"
    " last stop is drawn in the accent colour.")
def draw_chapter_map(c):
    inch(c)

    def one(p, color):
        dots(p, (-0.18, -0.06), 90, "ink")
        push(p, (-0.16, 0.0), (0.19, -0.02), bend=0.12, width=1.3)

    def meet(p, color):
        p.circle((-0.16, -0.05), 0.07, fill="ink", color="ink")
        p.circle((0.16, -0.05), 0.07, fill="white", color="ink", width=1.0)
        push(p, (-0.14, 0.05), (0.14, 0.04), bend=0.09, width=1.0)

    def swap(p, color):
        p.text((-0.2, -0.08), "N", pos="center")
        p.text((0.02, -0.08), "C", pos="center")
        p.text((0.23, -0.08), "X", pos="center")
        p.segment((0.08, -0.08), (0.17, -0.08), width=1.1)
        push(p, (-0.19, 0.0), (0.0, 0.0), bend=0.07, width=0.9)
        push(p, (0.13, -0.05), (0.25, 0.0), bend=0.06, width=0.9)

    def three(p, color):
        push(p, (-0.18, 0.08), (0.18, 0.08), bend=0.09, width=1.1)
        p.arrow((-0.18, 0.0), (0.18, 0.0), width=1.0, both=True)
        p.arrow((-0.18, -0.1), (0.18, -0.1), width=0.9)
        p.arrow((0.18, -0.165), (-0.18, -0.165), width=0.9)

    def judge(p, color):
        tick(p, (-0.12, 0), 0.08)
        tick(p, (0.13, 0), 0.08, good=False)

    def dip(p, color):
        two_peaks(Part(p, (-0.24, -0.18)), 0.48, 0.38, 0.4)

    chapter_map(
        c,
        [
            ("The arrow|follows the|electrons", one),
            ("Nucleophile|and|electrophile", meet),
            ("A bond made|and a bond|broken", swap),
            ("Three arrows,|three|meanings", three),
            ("Rules that|forbid a|wrong arrow", judge),
            ("Reading a|mechanism", dip),
        ],
        width=5.02,
        r=0.33,
    )
