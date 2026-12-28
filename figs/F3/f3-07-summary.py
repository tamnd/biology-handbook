"""F3, Chapter 7, fig:f3-07-summary. The one move, the four rules and the dip of the intermediate."""

from _f3_07 import two_peaks
from _f3_kit import CODE, Part, ball, dots, frame, inch, panels, push, tick  # noqa: F401
from bhb.figlib import figure


@figure("f3-07-summary",
    size=(5.13, 2.3),
    alt="Three panels. The left panel shows the one move: an atom with a lone pair, marked rich, sends a"
    " curved arrow to an atom marked with a part positive charge, poor, labelled the arrow runs from"
    " nucleophile to electrophile. The middle panel lists the four rules as a checklist: tail on"
    " electrons, head on an atom or a gap, no atom past four bonds, charge balances. The right panel shows"
    " a two-step energy graph with two peaks and a dip between them, the dip marked the reactive"
    " intermediate, below the peaks and above the start and product.")
def summary(c):
    inch(c)

    def move(p):
        ball(p, (-0.38, -0.05), 0.15, "Nu", fill="dna", k=0.75)
        dots(p, (-0.38, 0.16), 90, "accent")
        ball(p, (0.38, -0.05), 0.15, "E", fill="accent", k=0.8)
        p.label((0.38, 0.12), r"\delta^{+}", pos="above", color="accent", gap=0)
        push(p, (-0.34, 0.21), (0.25, 0.08), bend=0.12, width=1.2)
        p.text((-0.38, -0.32), "rich", pos="center", color="dna")
        p.text((0.38, -0.32), "poor", pos="center", color="accent")

    def rules(p):
        for i, words in enumerate(
            ("tail on electrons", "head on an atom or a gap", "at most four bonds", "charge balances")
        ):
            y = 0.35 - 0.24 * i
            tick(p, (-0.94, y), 0.05)
            p.text((-0.84, y), words, pos="right", gap=0)

    def dip(p):
        q = Part(p, (-0.58, -0.55))
        frame(q, 1.18, 0.95)
        d = two_peaks(Part(q, (0.08, 0.04)), 1.0, 0.8, 0.42) + (0.08, 0.04)
        q.point(d, color="accent", r=2.6)

    panels(
        c,
        [
            ("the one move", move, "from nucleophile|to electrophile"),
            ("the four rules", rules, "check every arrow"),
            ("two steps", dip, "the intermediate|rests in the dip"),
        ],
        high=2.05,
        wide=[1.45, 2.25, 1.45],
        middle=0.1,
    )
