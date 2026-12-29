"""M1, Chapter 13, fig:m1-13-filter. Yeast juice on a gelatin filter, and the gas that the two halves give (Harden 1914)."""

from _m1_13 import ENZ, SUB, Graph, inch, lines
from bhb.figlib import BACK, figure, tint

GAS = (("residue|and water", 8.3), ("filtrate", 0.0), ("residue and|filtrate", 90.3))


@figure("m1-13-filter", size=(5.29, 2.6), panels=2, ratios=(1, 1.35),
        alt="Left: a drawing of a clay wall filled with gelatin. Large plum balls stay above it, small dark dots pass"
            " and collect below. Right: a bar chart with three bars for carbon dioxide in cubic centimetres. The"
            " residue with water gives 8.3, the filtrate gives none, and the residue with the filtrate gives 90.3.")
def draw(a, b):
    inch(a)
    a.path([(0.0, 0.88), (1.55, 0.88), (1.55, 1.10), (0.0, 1.10)], closed=True, color="membrane", width=0.8,
           fill=tint("membrane", 0.72), layer=BACK)
    for x in (0.20, 0.52, 0.84, 1.16, 1.42):
        a.path([(x, 0.88), (x, 1.10)], color="white", width=2.6)
    for x, y in ((0.16, 1.26), (0.46, 1.27), (0.78, 1.25), (1.10, 1.27), (1.40, 1.25), (0.32, 1.50), (0.95, 1.50)):
        a.circle((x, y), 0.13, fill=tint(ENZ, 0.6), color=ENZ, width=0.8)
    for x, y in ((0.62, 1.46), (1.25, 1.49), (0.31, 1.18 + 0.02), (0.20, 1.0), (0.84, 0.95), (1.16, 1.02), (0.52, 0.80),
                 (0.95, 0.74), (0.24, 0.66), (0.70, 0.62), (1.22, 0.66), (1.42, 0.79), (0.40, 0.52), (1.04, 0.52), (1.36, 0.50)):
        a.point((x, y), color="ink", r=1.8)
    lines(a, (0.78, 1.78), "proteins stay", pos="center", color=ENZ)
    lines(a, (0.78, 0.24), "small molecules|pass", pos="center")
    a.caption = "the filter"

    inch(b)
    g = Graph(b, 2.45, 1.45, (0, 3), (0, 120), yticks=[0, 40, 80, 120], ylabel="carbon dioxide (cm³)")
    for k, (name, v) in enumerate(GAS):
        x = k + 0.5
        if v:
            p, q = g(x - 0.27, 0), g(x + 0.27, v)
            b.path([p, (q[0], p[1]), q, (p[0], q[1])], closed=True, color=SUB, width=0.8, fill=tint(SUB, 0.45))
        b.text(g(x, v), f"{v:g}", pos="above", size="small", gap=2)
        lines(b, g(x, 0) - (0, 0.05), name, pos="below", gap=1)
    b.caption = "the gas"
