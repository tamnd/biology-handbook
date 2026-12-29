"""B1, Chapter 10, fig:b1-10-tree-of-twelve (section 2). The tree of the data set, drawn with its root on the line between the bacteria and the rest."""

import re

from _b1_10 import DATA, head, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
IN = 5.0  # inches for one change for each place
X0, TOP, DY = 0.22, 3.42, 0.262

# (name, length) for a tip and (support, length, first, second) for a node. The numbers are those of tree.nwk.
BACTERIA = (100, 0.1536 / 2, ("Synechocystis_PCC_6803", 0.1084), (93, 0.0200, ("Escherichia_coli", 0.1209), (43, 0.0014, ("Bacillus_subtilis", 0.0874), ("Streptomyces_coelicolor", 0.0824))))
ARCHAEA = (100, 0.0449, (98, 0.0236, (81, 0.0134, ("Methanothermobacter_thermautotrophicus", 0.0819), ("Haloferax_volcanii", 0.1420)), ("Promethearchaeum_syntrophicum", 0.1502)),
           ("Saccharolobus_solfataricus", 0.1250))
EUKARYOTES = (100, 0.3247, ("Homo_sapiens", 0.1143), (67, 0.0166, ("Paramecium_caudatum", 0.0815), (84, 0.0129, ("Saccharomyces_cerevisiae", 0.0528), ("Arabidopsis_thaliana", 0.0593))))
TREE = (None, 0, BACTERIA, (None, 0.1536 / 2, ARCHAEA, EUKARYOTES))
NAMES = {"Synechocystis_PCC_6803": r"\textit{Synechocystis}", "Escherichia_coli": r"\textit{E. coli}", "Bacillus_subtilis": "hay bacillus", "Streptomyces_coelicolor": r"\textit{Streptomyces}",
         "Methanothermobacter_thermautotrophicus": r"\textit{Methanothermobacter}", "Haloferax_volcanii": r"\textit{Haloferax}", "Promethearchaeum_syntrophicum": r"\textit{Promethearchaeum}",
         "Saccharolobus_solfataricus": r"\textit{Saccharolobus}", "Homo_sapiens": "human", "Paramecium_caudatum": r"\textit{Paramecium}", "Saccharomyces_cerevisiae": "yeast",
         "Arabidopsis_thaliana": "thale cress"}


def check():
    """Stop when a number here is not in the file."""
    text = (DATA / "tree.nwk").read_text(encoding="utf-8")

    def walk(t):
        if len(t) == 2:
            assert f"{t[0]}:{t[1]:.4f}" in text, t
        else:
            if t[0] and t is not BACTERIA:
                assert f"){t[0]}:{t[1]:.4f}" in text, t[:2]
            walk(t[2])
            walk(t[3])

    walk(BACTERIA)
    walk(ARCHAEA)
    walk(EUKARYOTES)
    assert re.search(r"\)100:0\.1536", text)


@figure("b1-10-tree-of-twelve", size=(W, H), aspect="equal",
        alt="A tree on its side with twelve tips in three groups. Bacteria: Synechocystis, E. coli, hay bacillus and Streptomyces. Archaea: Methanothermobacter, Haloferax, "
            "Promethearchaeum and Saccharolobus. Eukaryotes: human, Paramecium, yeast and thale cress, on a long line of their own. The branch of each group has the support 100. "
            "Inside the groups the support is 93 and 43 for the bacteria, 98 and 81 for the archaea, 67 and 84 for the eukaryotes. A dashed line at the left marks the root. A bar "
            "shows 0.1 changes for each place.")
def tree(c):
    check()
    c.view(0, W, 0, H)
    count = [0]

    def draw(t, x):
        if len(t) == 2:
            k = count[0]
            count[0] += 1
            y = TOP - DY * k - 0.06 * (k // 4)
            e = x + IN * t[1]
            c.segment((x, y), (e, y), width=1.4)
            say(c, e + 0.05, y, NAMES[t[0]], pos="right")
            return y
        e = x + IN * t[1]
        a = draw(t[2], e)
        gap = TOP - DY * (count[0] - 0.5) - 0.06 * ((count[0] - 1) // 4)  # between the last tip of the one part and the first of the other
        b = draw(t[3], e)
        y = (a + b) / 2
        c.segment((e, a), (e, b), width=1.4)
        if t[1]:
            c.segment((x, y), (e, y), width=1.4)
        if t[0]:
            say(c, e + 0.04, gap, str(t[0]), pos="right", color="accent")
        return y

    r = draw(TREE, X0)
    c.path([(0.02, r), (X0, r)], color="ink", width=1.4, dash="dashed")
    for k, name in enumerate(("Bacteria", "Archaea", "Eukaryotes")):
        y0 = TOP - DY * 4 * k - 0.06 * k
        c.segment((4.36, y0 + 0.08), (4.36, y0 - 3 * DY - 0.08), width=2.0)
        head(c, 4.42, y0 - 1.5 * DY, name, pos="right")
    c.segment((X0, 0.14), (X0 + 0.1 * IN, 0.14), width=2.0)
    say(c, X0 + 0.1 * IN + 0.06, 0.14, "0.1", pos="right")
