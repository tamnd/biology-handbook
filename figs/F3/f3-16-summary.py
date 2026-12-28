"""F3, Chapter 16, fig:f3-16-summary. Four questions, their four charts, and the one molecule that fits them all."""

from _f3_16 import four_charts
from _f3_kit import CODE, Mol, Part, inch, panels  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-summary",
    size=(5.13, 3.0),
    alt="Four panels in a row, each a question and its chart. The first, how heavy, shows a mass spectrum"
    " with the molecular ion ringed. The second, which groups, shows an infrared trace with the carbonyl"
    " dip ringed. The third, what skeleton, shows an NMR spectrum with a quartet and a triplet ringed. The"
    " fourth, is it pure, shows a column with separated bands. Below the row an arrow runs to a single"
    " drawn structure, a chain of four carbons with a C=O on the second, labelled a named molecule,"
    " butanone.")
def summary(c):
    inch(c)

    def chart(kind):
        return lambda p: four_charts(Part(p, (0, -0.02)), kind, 1.08, 0.78, False)

    panels(
        c,
        [
            ("how heavy?", chart("mass"), "mass|spectrometry"),
            ("which groups?", chart("light"), "infrared|light"),
            ("what skeleton?", chart("signals"), "magnetic|resonance"),
            ("is it pure?", chart("column"), "chroma-|tography"),
        ],
        pitch=1.27,
        high=1.65,
        middle=0.08,
    )
    c.arrow((2.54, -0.87), (2.54, -1.12), width=1.4)
    Mol(c, (2.32, -1.62), "C1 0,0; C2 C1 30; O1:O C2 90 = 0.95; C3 C2 -30; C4 C3 30", b=0.27, width=1.4, hi="O1 C2=O1")
    c.text((2.1, -1.57), "a named molecule:", pos="left", gap=0)
    c.text((3.2, -1.57), "butanone", pos="right", gap=0, color="accent")
