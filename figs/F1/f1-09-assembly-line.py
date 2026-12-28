"""F1, Chapter 9, fig:assembly-line. One assembly line: a machine reads a template and adds monomers to a growing
chain at a rate k. The time to build a chain of N monomers is its length divided by the rate, t = N / k.
"""

from _f1_09 import CODE, square_chain, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-09-assembly-line", size=(w(0.85), 1.85), aspect="equal",
        alt="A single assembly line drawn as a track. A machine sits on the track and adds square beads to a growing"
            " chain that trails behind it to the left, while a long thin template runs under the track to the right,"
            " still to be read. Above the machine a label reads it adds k monomers each second. Below the track a"
            " formula reads time equals length over rate, t equals N over k. A short worked note beside it reads N"
            " equals 300 monomers, k equals 20 each second, so t equals 15 seconds. The picture shows that the build"
            " time is the chain length divided by the speed of the machine.")
def assembly_line(c):
    # the unit of the canvas is one inch
    c.segment((0.05, 0.98), (4.4, 0.98), color="muted", width=0.8)                  # the track
    square_chain(c, 0.2, 1.25, 8, 0.24, 0.09)                                       # the growing chain
    c.text((0.1, 1.53), "\\strut growing chain", pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.rounded_rect(2.0, 1.02, 2.65, 1.5, 0.12, color="ink", width=1.2, fill="light")    # the machine
    c.text((2.32, 1.72), "\\strut adds $k$ monomers each second", pos="center", size="footnotesize")
    # the template under the track to the right, still to be read
    c.segment((2.32, 0.86), (4.4, 0.86), color="ink", width=1.0)
    for k in range(17):
        c.segment((2.4 + 0.125 * k, 0.86), (2.4 + 0.125 * k, 0.79), color="ink", width=0.7)
    c.text((3.36, 0.65), "\\strut template, still to be read", pos="center", size="footnotesize", color="mutedtext")
    # the rule and the worked note
    c.text((0.75, 0.22), r"$t = \dfrac{N}{k}$", pos="center")
    c.text((2.9, 0.22), r"$N = 300,\quad k = 20/\mathrm{s},\quad t = 15\,\mathrm{s}$",
           pos="center", size="footnotesize", color="mutedtext")
