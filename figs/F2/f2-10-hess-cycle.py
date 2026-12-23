"""F2, Chapter 10, fig:hess-cycle. Two routes from carbon to carbon dioxide give the same total."""

from _f2_10 import CODE, level, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-hess-cycle", size=(w(0.9), 3.0), aspect="auto",
        alt="A triangle of three energy levels for burning carbon. The top level is carbon plus oxygen. A long arrow"
            " down the right side goes straight to the bottom level, carbon dioxide, marked minus 394 kilojoules per"
            " mole. On the left, two shorter arrows pass through a middle level, carbon monoxide: the first from the"
            " top to the middle marked minus 111 kilojoules per mole, the second from the middle to the bottom marked"
            " minus 283 kilojoules per mole. The two left steps add to the one right step.")
def hess_cycle(c):
    # three levels: top (C+O2), middle (CO), bottom (CO2)
    level(c, 1.2, 3.4, 3.0, color="ink", width=1.0)
    level(c, 0.7, 2.2, 1.7, color="ink", width=1.0)
    level(c, 1.2, 3.4, 0.5, color="ink", width=1.0)
    c.label((2.3, 3.2), r"\mathrm{C} + \mathrm{O_2}", pos="center", size="footnotesize", color="ink")
    c.label((1.45, 1.9), r"\mathrm{CO} + \frac{1}{2}\mathrm{O_2}", pos="center", size="footnotesize", color="ink")
    c.label((2.3, 0.25), r"\mathrm{CO_2}", pos="center", size="footnotesize", color="ink")
    # right route: straight down
    c.arrow((3.1, 3.0), (3.1, 0.5), color="ink", width=1.0)
    c.text((3.25, 1.75), "-394 kJ/mol", pos="right", size="footnotesize", color="ink")
    # left route: two steps through CO
    c.arrow((1.9, 3.0), (1.45, 1.75), color="accent", width=1.0)
    c.text((1.0, 2.5), "-111", pos="center", size="footnotesize", color="accent")
    c.arrow((1.45, 1.65), (1.9, 0.5), color="accent", width=1.0)
    c.text((1.0, 1.0), "-283", pos="center", size="footnotesize", color="accent")
    c.text((2.3, 3.6), "kJ/mol", pos="center", size="footnotesize", color="accent")
