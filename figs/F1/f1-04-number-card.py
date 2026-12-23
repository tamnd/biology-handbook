"""F1, Chapter 4, fig:number-card. One benchmark taken apart, the volume of an E. coli cell: a value, an organism, a
condition and a source, each named. A benchmark is these four parts together, not a bare digit [milo2015].
"""

from _f1_04 import CODE, w  # noqa: F401
from bhb.figlib import figure

PARTS = [
    (3.75, r"1\ \mu\mathrm{m}^3", True, "the value"),
    (2.85, "E. coli", False, "the organism"),
    (1.95, "a rich, warm broth", False, "the condition"),
    (1.05, r"Milo \& Phillips", False, "the source"),
]


@figure("f1-04-number-card", size=(w(0.8), 2.6), aspect="auto",
        alt="One benchmark number taken apart, written as a card with two columns. The left column lists the four"
            " parts of the number, top to bottom: the value one cubic micrometre; the organism Escherichia coli; the"
            " condition, a rich warm broth; and the source, Milo and Phillips. The right column names each part in"
            " turn: the value, the organism, the condition, and the source. A dotted line divides the two columns."
            " The card shows that a benchmark is a value, an organism, a condition and a source together, not a bare"
            " digit.")
def number_card(c):
    c.rounded_rect(-0.4, 0.4, 9.4, 4.7, 0.3, color="muted", width=1.0, fill="white")
    c.text((0.2, 4.35), "a benchmark number", pos="right", size="small")
    c.segment((5.0, 0.7), (5.0, 4.0), color="muted", width=0.4, dash="dotted")
    for y, text, is_math, name in PARTS:
        if is_math:
            c.label((0.4, y), text, pos="right", size="large", color="ink")
        else:
            c.text((0.4, y), text, pos="right", size="small", color="ink")
        c.text((5.3, y), name, pos="right", size="footnotesize", color="mutedtext")
