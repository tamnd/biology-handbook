"""E1, Chapter 6, fig:e1-06-balance (03-heterozygote-advantage.md). The share of the normal allele from two starts, with
the fitness values 0.734, 1 and 0, which put the balance at 0.79 (calculated)."""

from _e1_06 import CODE, frame, path, sheet, w, words  # noqa: F401
from bhb.figlib import figure

LEVEL = 0.79
W11 = 2 - 1 / LEVEL            # the fitness of the normal pair that puts the balance at 0.79


@figure("e1-06-balance", size=(w(0.95), 7.2 / 2.54), aspect="equal",
        alt="A graph of the share of the normal allele against generation 0 to 30. One curve starts at 0.5 and rises."
            " Another starts at 0.975 and falls. Both bend into a dashed level line at 0.79. A third, thin dashed curve"
            " starts at 0.5 and goes on up towards 1; it is the rule for a plain recessive lethal.")
def balance(c):
    low, high = path(0.5, 30, W11, 1, 0), path(0.975, 30, W11, 1, 0)
    plain = [1 - 0.5 / (1 + 0.5 * t) for t in range(31)]
    assert round(W11, 2) == 0.73 and abs(low[-1] - LEVEL) < 0.002 and abs(high[-1] - LEVEL) < 0.005
    sheet(c, 12.75, 7.2)
    f = frame(c, (0, 30), (0.4, 1), (1.0, 1.35, 12.2, 5.95), range(0, 31, 5), (0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1),
              "generation", "share of the normal allele")
    c.segment(f(0, LEVEL), f(30, LEVEL), color="ink", width=0.9, dash="dashed")
    f.curve((range(31), plain), color="muted", width=0.9, dash="dashed")
    f.curve((range(31), high))
    f.curve((range(31), low))
    f.point(0, 0.5, color="accent", r=2.4)
    f.point(0, 0.975, color="accent", r=2.4)
    c.text(f(21, 0.75), "the balance, 0.79", pos="center")
    c.text(f(21, 0.852), "a plain recessive lethal", pos="center", color="muted")
    c.text(f(4, 0.65), "with heterozygote advantage", pos="right", color="accent")
