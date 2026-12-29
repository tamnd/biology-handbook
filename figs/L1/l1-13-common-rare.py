"""L1, Chapter 13, fig:l1-13-common-rare (01-count-the-kinds.md). The trees of each of the 225 species of Barro Colorado Island in 1982, the most common first."""

from _l1_13 import BCI, CODE, chart, lines, w  # noqa: F401
from bhb.figlib import figure

TOP = 15
assert sum(BCI[:TOP]) > sum(BCI) / 2 > sum(BCI[:TOP - 1])


@figure("l1-13-common-rare", size=(w(1), 2.7), aspect="auto",
        alt="A graph with 225 thin bars, one for each species, in the order from the most common to the rarest. The number of trees goes from 0 to 1,800. The first two bars reach about 1,700, and the bars fall fast. The first 15 bars"
            " are dark red, with the words 15 species, half of all trees. The other 210 bars are grey and soon too low to see, with the words 210 species, the other half.")
def common_rare(c):
    chart(c, (0, 228), (0, 1800), "species, from the most common to the rarest", "trees in 50 hectares", (1, 50, 100, 150, 200, 225), (0, 500, 1000, 1500),
          ylabels=["0", "500", "1{,}000", "1{,}500"], over=(4, 60))
    for k, n in enumerate(BCI):
        c.polygon([(k + 0.5, 0), (k + 1.5, 0), (k + 1.5, n), (k + 0.5, n)], fill="accent" if k < TOP else "muted", color="accent" if k < TOP else "muted", width=0.1)
    lines(c, 22, 1150, ["15 species:"], pos="right", color="accent")
    lines(c, 22, 980, ["half of all trees"], pos="right", color="accent")
    lines(c, 100, 560, ["210 species:"], pos="right", color="mutedtext")
    lines(c, 100, 390, ["the other half"], pos="right", color="mutedtext")
