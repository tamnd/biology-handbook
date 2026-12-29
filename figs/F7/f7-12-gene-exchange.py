"""F7, Chapter 12, fig:f7-12-gene-exchange. A gene of yeast is exchanged for a mark, in four panels."""

from _f7_12 import CODE, card, cross, dish, ends, inch, rod, say  # noqa: F401
from bhb.figlib import figure


PANELS = 4
W, H = 2.57, 1.3


def chromosome(c, x, y, mid, words):
    rod(c, x - 1.15, x + 1.15, y)
    ends(c, x, y, mid, words=words)


@figure(
    "f7-12-gene-exchange",
    size=(5.29, 3.5),
    alt=(
        "Four panels. Panel a: a loose piece with an orange mark between two striped ends, above a chromosome "
        "with gene X in blue between the same two ends. Panel b: the ends lie side by side and two crosses join "
        "them. Panel c: the chromosome carries the mark, and the loose piece carries X. Panel d: a dish with a "
        "few dots, and under it a chromosome with the mark."
    ))
def gene_exchange(c):
    inch(c)
    for k, title in enumerate(("(a)~a piece with a mark", "(b)~the ends meet", "(c)~the exchange", "(d)~who can grow?")):
        x, y = W / 2 + (W + 0.15) * (k % 2), -(H + 0.38) * (k // 2)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x - W / 2, y - H / 2 - 0.14), r"\strut " + title, pos="right", gap=0)
        if k == 0:
            ends(c, x, y + 0.36, "series2", words="mark")
            chromosome(c, x, y - 0.22, "series1", "X")
            say(c, x, y - 0.47, "chromosome")
        elif k == 1:
            ends(c, x, y + 0.2, "series2", words="mark")
            chromosome(c, x, y - 0.2, "series1", "X")
            for s in (-0.53, 0.53):
                cross(c, x + s, y, 0.09, width=2.2)
        elif k == 2:
            ends(c, x, y + 0.36, "series1", words="X")
            chromosome(c, x, y - 0.22, "series2", "mark")
            say(c, x + 0.76, y + 0.36, "lost", pos="right", gap=0)
            say(c, x, y - 0.47, "chromosome")
        else:
            dish(c, x - 0.78, y, 0.46, 9, 5, "#D8C48A", 0.045)
            c.arrow((x - 0.28, y), (x - 0.02, y), color="muted", width=1.2)
            rod(c, x + 0.05, x + 1.2, y)
            ends(c, x + 0.62, y, "series2", 0.27, 0.2, words="mark")
            say(c, x + 0.62, y - 0.3, "in every cell")
