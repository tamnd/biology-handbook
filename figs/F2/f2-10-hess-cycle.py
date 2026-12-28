"""F2, Chapter 10, fig:hess-cycle. Two routes from carbon to carbon dioxide give the same total."""

from _f2_10 import CODE, level, w
from bhb.figlib import figure

KJ = 2.3 / 394            # inches for one kilojoule per mole
TOP, MIDDLE, BOTTOM = 0.0, -111 * KJ, -394 * KJ


@figure("f2-10-hess-cycle", size=(w(0.9), 3.1),
        alt="A triangle of three energy levels for burning carbon. The top level is carbon plus oxygen. A long arrow"
            " down the right side goes straight to the bottom level, carbon dioxide, marked minus 394 kilojoules per"
            " mole. On the left, two shorter arrows pass through a middle level, carbon monoxide: the first from the"
            " top to the middle marked minus 111 kilojoules per mole, the second from the middle to the bottom marked"
            " minus 283 kilojoules per mole. The two left steps add to the one right step.")
def hess_cycle(c):
    level(c, 0, 3.6, TOP)
    c.label((1.8, TOP), r"\mathrm{C} + \mathrm{O_2}", pos="above")
    level(c, 0, 1.55, MIDDLE)
    c.label((1.6, MIDDLE), r"\mathrm{CO} + \frac{1}{2}\,\mathrm{O_2}", pos="right")
    level(c, 0, 3.6, BOTTOM)
    c.label((1.8, BOTTOM), r"\mathrm{CO_2}", pos="below")
    for x, a, b, words, colour in ((0.55, TOP, MIDDLE, "$-111$ kJ/mol", "accent"), (0.55, MIDDLE, BOTTOM, "$-283$ kJ/mol", "accent"),
                                   (3.1, TOP, BOTTOM, "$-394$ kJ/mol", "ink")):
        c.arrow((x, a), (x, b + 0.02), color=colour, width=1.3)
        c.text((x + 0.07, (a + b) / 2), words, pos="right", color=colour)
