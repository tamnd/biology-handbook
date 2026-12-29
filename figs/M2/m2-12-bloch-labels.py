"""M2, Chapter 12, fig:m2-12-bloch-labels. Which carbon of acetate each carbon atom of cholesterol comes from."""

from _m2_12 import NUMBER, Mol, cholesterol, inch, lines, unit_origin
from bhb.figlib import figure

R = 0.092


def disc(c, p, kind, word):
    hot = kind == "m"
    c.circle(p, R, n=32, fill="accent" if hot else "white", color="accent" if hot else "ink", width=1.0, layer=8)
    c.label(p, r"\scriptstyle " + word if len(word) > 2 else word, pos="center", color="white" if hot else "ink")


@figure(
    "m2-12-bloch-labels",
    size=(5.3, 3.5),
    alt=(
        "The skeleton of cholesterol with a numbered disc on each of its 27 carbon atoms. Fifteen discs are full: they come from"
        " the methyl carbon of acetate, 1, 3, 5, 7, 9, 13, 15, 17, 18, 19, 21, 22, 24, 26 and 27. Twelve are open: they come from"
        " the carboxyl carbon, 2, 4, 6, 8, 10, 11, 12, 14, 16, 20, 23 and 25. Along the chain and round the rings the two kinds"
        " mostly take turns. At the top left acetate as the key."
    ))
def labels(c):
    inch(c)
    m = cholesterol(c, (2.65, 1.55), b=0.375, width=1.2)
    origin = unit_origin()
    for i, name in enumerate(m.ids):
        n = NUMBER.get(i)
        if n:
            disc(c, m.xy[name] + m.at, origin[n], str(n))
    x, y = 0.35, 3.0
    Mol(c, (x, y), "C1 0,0; C2 C1 30; O1 C2 90 =; O2:O- C2 -30", b=0.36, width=1.2)
    p, q = (x, y), (x + 0.36 * 0.866, y + 0.18)
    for a, kind in ((p, "m"), (q, "c")):
        c.circle(a, R, n=32, fill="accent" if kind == "m" else "white", color="accent" if kind == "m" else "ink", width=1.0, layer=8)
    c.text((x + 0.75, y + 0.3), "acetate", pos="right")
    lines(c, (x - 0.12, y - 0.3), "methyl carbon:|15 atoms", pos="right", align="left", color="accent")
    lines(c, (x - 0.12, y - 0.72), "carboxyl carbon:|12 atoms", pos="right", align="left")
