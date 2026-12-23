"""F1, Chapter 2, fig:powers-line. A ladder of the powers of ten in metres, with prefixes and a few living things set
at their size.
"""

from _f1_02 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-02-powers-line", size=(w(0.95), 3.5), aspect="auto",
        alt="A vertical ladder of the powers of ten in metres, from ten to the minus nine at the bottom to ten to the"
            " nine at the top. Marks name the prefixes nano, micro, milli, kilo, mega and giga. Living things sit at"
            " their size: a protein near a hundred nanometres, a bacterium near a micrometre, a human cell near ten"
            " micrometres, an ant near a millimetre, a person near a metre, a whale near thirty metres, and a forest"
            " near a kilometre.")
def powers_line(c):
    c.segment((0, -9.6), (0, 9.6), color="ink", width=1.0, arrows="<->")
    ticks = [(-9, "10^{-9}\\,\\text{m}", "nano"), (-6, "10^{-6}\\,\\text{m}", "micro"),
             (-3, "10^{-3}\\,\\text{m}", "milli"), (0, "10^{0}\\,\\text{m}", ""),
             (3, "10^{3}\\,\\text{m}", "kilo"), (6, "10^{6}\\,\\text{m}", "mega"),
             (9, "10^{9}\\,\\text{m}", "giga")]
    for yv, lab, pre in ticks:
        c.tick((0, yv), (1, 0), length=4.5)
        c.text((-0.25, yv), "$" + lab + "$", pos="left", size="footnotesize")
        if pre:
            c.text((-0.25, yv - 0.55), pre, pos="left", size="footnotesize", color="muted")
    marks = [(-7, "protein"), (-6, "bacterium"), (-5, "human cell"), (-3, "ant"),
             (0, "person"), (1.5, "whale"), (3, "forest")]
    for yv, name in marks:
        c.point((0.25, yv), color="accent", r=2.2)
        c.text((0.5, yv), name, pos="right", size="footnotesize", color="accent")
