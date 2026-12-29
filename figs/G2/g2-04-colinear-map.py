"""G2, Chapter 4, fig:g2-04-colinear-map. The sites of ten mutants of trpA in their order, and the places that they change in
the chain of 268 amino acids (Yanofsky and others, 1964 and 1967)."""

from _g2_04 import CODE, DNA, HOT, SHADE, box, inch, say  # noqa: F401
from bhb.figlib import figure

W, N = 5.0, 268
SITES = [(("A3",), 49), (("A33",), 49), (("A446",), 175), (("A487",), 177), (("A223",), 183), (("A23",), 211), (("A46",), 211),
         (("A187",), 213), (("A78", "A58"), 234), (("A169",), 235)]
FAN = {49: 49, 175: 157, 177: 172, 183: 187, 211: 205, 213: 220, 234: 238, 235: 253}


@figure(
    "g2-04-colinear-map",
    size=(5.3, 3.1),
    alt=(
        "Two horizontal bars. The upper one is the gene with ten marks in even steps: A3, A33, A446, A487, A223, A23, A46, A187, "
        "the pair A78 and A58, and A169. The lower bar is the chain of 268 amino acids to scale, with marks at 49, 175, 177, 183, "
        "211, 213, 234 and 235. Lines join each site with its place, and no two lines cross."
    ))
def colinear_map(c):
    inch(c)

    def at(n):
        return W * (n - 0.5) / N

    top, low = 1.75, 0.3
    box(c, 0, W, top, 0.15, fill=DNA, color=DNA)
    box(c, 0, W, low, 0.15, fill=SHADE, color="ink")
    for k, (names, n) in enumerate(SITES):
        x = 0.27 + k * (W - 0.54) / 9
        c.segment((x, top - 0.075), (at(n), low + 0.075), color=HOT, width=1.2)
        c.segment((x, top - 0.075), (x, top + 0.13), color=HOT, width=1.6)
        for j, name in enumerate(names):
            c.text((x, top + 0.23 + 0.17 * j), r"\strut " + name, gap=0)
    for n, m in FAN.items():
        c.segment((at(n), low + 0.075), (at(n), low - 0.075), color=HOT, width=1.4)
        c.path([(at(n), low - 0.075), (at(n), low - 0.12), (at(m), low - 0.24)], color="ink", width=0.6)
        c.text((at(m), low - 0.33), str(n), gap=0)
    y = low - 0.58
    c.segment((at(1), y), (at(N), y), color="muted", width=0.9)
    for n in (1, 50, 100, 150, 200, 268):
        c.segment((at(n), y), (at(n), y - 0.05), color="muted", width=0.9)
        c.text((at(n), y - 0.15), str(n), gap=0, color="muted")
    say(c, 0.0, top + 0.62, "the gene \\emph{trpA}: sites in their order", pos="right")
    say(c, 0.0, low + 0.24, "the chain", pos="right")
    say(c, W / 2, y - 0.36, "number of the amino acid", color="muted")
