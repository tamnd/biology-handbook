"""B1, Chapter 10, fig:b1-10-shared-pieces (section 2). The share of equal pieces of ribosomal RNA for the 66 pairs of twelve organisms."""

import csv

from _b1_10 import DATA, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
S = 0.268
X0, Y0 = 1.92, 3.27
ROWS = [("Escherichia_coli", r"\textit{E. coli}"), ("Bacillus_subtilis", "hay bacillus"), ("Streptomyces_coelicolor", r"\textit{Streptomyces}"), ("Synechocystis_PCC_6803", r"\textit{Synechocystis}"),
        ("Methanothermobacter_thermautotrophicus", r"\textit{Methanothermobacter}"), ("Haloferax_volcanii", r"\textit{Haloferax}"), ("Saccharolobus_solfataricus", r"\textit{Saccharolobus}"),
        ("Promethearchaeum_syntrophicum", r"\textit{Promethearchaeum}"), ("Homo_sapiens", "human"), ("Saccharomyces_cerevisiae", "yeast"), ("Arabidopsis_thaliana", "thale cress"), ("Paramecium_caudatum", r"\textit{Paramecium}")]


@figure("b1-10-shared-pieces", size=(W, H), aspect="equal",
        alt="A square table of twelve rows and twelve columns with grey squares, darker for a larger share. The rows are E. coli, hay bacillus, Streptomyces, Synechocystis, "
            "Methanothermobacter, Haloferax, Saccharolobus, Promethearchaeum, human, yeast, thale cress and Paramecium. Three framed blocks of four by four squares on the "
            "diagonal are dark: bacteria with values of 0.22 to 0.30, archaea with 0.12 to 0.30, eukaryotes with 0.25 to 0.34. All squares outside the frames are pale, from "
            "0.03 to 0.10.")
def shared(c):
    c.view(0, W, 0, H)
    table = {r["sequence"]: r for r in csv.DictReader(open(DATA / "shared-pieces.csv", encoding="utf-8"))}
    for i, (key, name) in enumerate(ROWS):
        y = Y0 - S * (i + 0.5)
        say(c, X0 - 0.36, y, name, pos="left")
        say(c, X0 - 0.07, y, str(i + 1), pos="left")
        say(c, X0 + S * (i + 0.5), Y0 + 0.12, str(i + 1))
        for j, (other, _) in enumerate(ROWS):
            if i == j:
                continue
            v = float(table[key][other])
            x = X0 + S * j
            c.polygon([(x, y - S / 2), (x + S, y - S / 2), (x + S, y + S / 2), (x, y + S / 2)], fill=tint("ink", round(max(0.0, 0.99 - 2.2 * v), 2)), color="white", width=0.6)
            say(c, x + S / 2, y, str(round(100 * v)), color="white" if v > 0.18 else "ink")
    for k in range(3):
        a, b = X0 + 4 * S * k, Y0 - 4 * S * k
        c.path([(a, b), (a + 4 * S, b), (a + 4 * S, b - 4 * S), (a, b - 4 * S), (a, b)], color="accent", width=2.2)
