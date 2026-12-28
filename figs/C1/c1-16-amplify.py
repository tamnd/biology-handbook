"""C1, Chapter 16, fig:amplify. Why a slow stem cell can still feed a fast tissue: a few doublings of the committed
cells turn one cell into thousands. Schematic, not to scale."""


from _c1_kit import inches
from bhb.figlib import figure, tint

from _c1_16 import COMMIT, GENE, STEM, cell, w

CODE = "C1"

ROUNDS = 12
assert 2 ** 10 == 1024
assert 2 ** ROUNDS == 4096


@figure("c1-16-amplify", size=(w(0.9), 2.95), alt="Two rows. The top row shows one stem cell that divides slowly, about once a year, into two cells. The "
            "bottom row shows a committed cell doubling again and again: one, two, four, eight, sixteen, and so on, "
            "reaching about four thousand cells after twelve rounds. A bracket over the bottom row is labelled "
            "amplification.")
def amplify(c):
    inches(c, w(0.9), 2.95)
    y, r = 2.36, 0.2
    cell(c, (0.3, y), r, STEM, "slow")
    c.segment((0.62, y), (3.6, y), width=1.2)
    c.arrow((3.55, y), (3.8, y + 0.2), width=1.2)
    c.arrow((3.55, y), (3.8, y - 0.2), width=1.2)
    cell(c, (4.05, y + 0.25), r, STEM, "slow")
    cell(c, (4.05, y - 0.25), r, COMMIT, "sent")
    c.text((2.1, y + 0.03), "one slow division, about once a year", pos="above")
    c.text((0.3, y - 0.22), "stem cell", pos="below", color=STEM)
    # the daughter that commits goes down and starts the cascade
    c.path([(4.05, y - 0.5), (4.05, 1.64), (0.12, 1.64), (0.12, 1.2)], arrow="->", color=COMMIT, width=1.0)
    c.text((2.1, 1.66), "a daughter commits", pos="above", color=COMMIT)
    xs, q, _low = (0.12, 0.72, 1.36, 2.02, 2.76), 0.075, 0.78
    for k, x in enumerate(xs):
        n = 2 ** k
        cols = (1, 1, 2, 2, 4)[k]
        for i in range(n):
            p = (x + (i % cols - (cols - 1) / 2) * 2.1 * q, 1.02 + ((i // cols) - (n // cols - 1) / 2) * 2.1 * q)
            c.circle(p, q, color=COMMIT, width=0.6, fill=tint(COMMIT, 0.6))
            c.circle(p, 0.36 * q, color=None, fill=tint(GENE, 0.3))
        c.text((x, 0.56), f"{n}", pos="center")
        if k < 4:
            wide = ((1, 1, 2, 2, 4)[k + 1]) * 1.05 * q
            c.arrow((x + cols * 1.05 * q + 0.07, 1.02), (xs[k + 1] - wide - 0.05, 1.02), width=0.9)
    c.arrow((3.12, 1.02), (3.62, 1.02), width=0.9, dash="dashed")
    c.text((4.05, 1.02), "4096", pos="center", color=COMMIT, size="normalsize")
    c.text((4.05, 0.56), "after 12 rounds", pos="center")
    c.brace((4.62, 0.4), (0.0, 0.4), label="amplification: fast rounds, each one doubles", color="accent", math=False)
