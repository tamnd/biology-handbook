"""M2, Chapter 14, fig:m2-14-six-parents. The twenty amino acids by the number of steps from the central map in
Escherichia coli K-12 (counts from the pathway comments of UniProt)."""

from _m2_14 import inch, lines
from bhb.figlib import figure

X0, S, R = 1.42, 0.232, 0.148
# a leaf: name, first step of its own line, last step, essential for people; the last leaf of a group is the trunk
GROUPS = [
    ("pyruvate", [("alanine", 0, 1, 0), ("leucine", 3, 7, 1), ("valine", 0, 4, 1)]),
    ("oxaloacetate", [("aspartate", 1, 1, 0), ("asparagine", 1, 2, 0), ("lysine", 3, 10, 1), ("methionine", 4, 8, 1),
                      ("threonine", 0, 6, 1), ("isoleucine", 6, 11, 1)]),
    ("2-oxoglutarate", [("glutamate", 1, 1, 0), ("glutamine", 1, 2, 0), ("proline", 1, 4, 0), ("arginine", 0, 9, 0)]),
    ("3-phosphoglycerate", [("serine", 3, 3, 0), ("glycine", 3, 4, 0), ("cysteine", 0, 5, 0)]),
    ("phosphoenolpyruvate|and a sugar", [("phenylalanine", 8, 10, 1), ("tyrosine", 7, 10, 0), ("tryptophan", 0, 12, 1)]),
    ("ribose 5-phosphate", [("histidine", 0, 10, 1)]),
]


@figure(
    "m2-14-six-parents",
    size=(5.3, 3.6),
    alt=(
        "Six parents on the left; from each one lines run to the right to its amino acids, with one dot for each step. Pyruvate:"
        " alanine 1, leucine 7, valine 4. Oxaloacetate: aspartate 1, asparagine 2, lysine 10, methionine 8, threonine 6,"
        " isoleucine 11. 2-Oxoglutarate: glutamate 1, glutamine 2, proline 4, arginine 9. 3-Phosphoglycerate: serine 3,"
        " glycine 4, cysteine 5. Phosphoenolpyruvate and a sugar: phenylalanine 10, tyrosine 10, tryptophan 12. Ribose"
        " 5-phosphate: histidine 10. The nine lines in colour, the essential amino acids, are 4 to 12 steps long."
    ))
def parents(c):
    inch(c)
    at = lambda s: X0 + S * s  # noqa: E731
    y = 0.0
    for name, leaves in GROUPS:
        rows = {leaf[0]: y - R * k for k, leaf in enumerate(leaves)}
        trunk = next((n for n, a, b, e in reversed(leaves) if a == 0), leaves[-1][0])
        for n, a, b, e in leaves:
            tone = "accent" if e else "ink"
            home = rows[trunk]
            if n == "phenylalanine":
                home = rows["tyrosine"]
            if n != trunk:
                c.segment((at(a), home), (at(a), rows[n]), color=tone, width=1.1, layer=2)
            c.segment((at(a), rows[n]), (at(b), rows[n]), color=tone, width=1.3, layer=3)
            if n == "tyrosine":  # the first step after chorismate serves phenylalanine too
                c.path([(at(7), home), (at(7), rows[n]), (at(8), rows[n])], color="accent", width=1.3, layer=3)
            for k in range(a + 1, b + 1) if b > a else [b]:
                t = "accent" if n == "tyrosine" and k == 8 else tone
                c.circle((at(k), rows[n]), 0.026, n=14, fill=t, color=t, width=0.3, layer=4)
            c.text((at(b) + 0.05, rows[n]), n, pos="right", color=tone)
        mid = rows[trunk]
        c.circle((at(0), mid), 0.045, n=20, fill="ink", width=0.4, layer=5)
        if "|" in name:
            mid += 0.09
        lines(c, (at(0) - 0.07, mid), name, pos="left", align="right")
        y -= R * len(leaves) + 0.045
    c.segment((at(0), y), (at(12), y), color="muted", width=1.0)
    for k in range(0, 13, 2):
        c.segment((at(k), y), (at(k), y - 0.035), color="muted", width=0.8)
        c.label((at(k), y - 0.045), str(k), pos="below")
    c.text((at(0) - 0.12, y - 0.1), "steps", pos="left")
