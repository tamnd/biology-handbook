"""F1, Chapter 9, fig:assembly-line. One assembly line: a machine reads a template and adds monomers to a growing

chain at a rate k. The time to build a chain of N monomers is its length divided by the rate, t = N / k.
"""

from _f1_09 import CODE, machine, square_chain, w  # noqa: F401
from bhb.figlib import figure


@figure("f1-09-assembly-line", size=(w(0.85), 2.9), aspect="auto",
        alt="A single assembly line drawn as a track. A machine sits on the track and adds square beads to a growing"
            " chain that trails behind it to the left, while a long thin template runs under the track to the right,"
            " still to be read. Above the machine a label reads it adds k monomers each second. Below the track a"
            " formula reads time equals length over rate, t equals N over k. A short worked note beside it reads N"
            " equals 300 monomers, k equals 20 each second, so t equals 15 seconds. The picture shows that the build"
            " time is the chain length divided by the speed of the machine.")
def assembly_line(c):
    ymid = 6.6
    # the template runs under the track to the right, still to be read
    c.segment((5.2, ymid - 1.4), (9.6, ymid - 1.4), color="muted", width=1.0)
    c.text((9.6, ymid - 1.4), "template", pos="right", size="footnotesize", color="mutedtext")
    # the track
    c.segment((0.4, ymid - 1.0), (9.6, ymid - 1.0), color="muted", width=0.8)
    # the growing chain of monomers to the left of the machine
    square_chain(c, 0.9, ymid, 6, 0.72, 0.28)
    c.text((0.6, ymid + 0.9), "growing chain", pos="right", size="footnotesize", color="mutedtext")
    # the machine, adding the next monomer
    machine(c, 5.3, ymid, s=0.95)
    c.text((5.3, ymid + 1.2), "adds k monomers each second", pos="above", size="footnotesize")
    # the rule and the worked note
    c.text((5.0, 3.0), r"$t = \dfrac{N}{k}$", pos="center")
    c.text((5.0, 1.4), r"$N = 300,\ k = 20/\mathrm{s} \Rightarrow t = 15\,\mathrm{s}$",
           pos="center", size="footnotesize", color="mutedtext")
