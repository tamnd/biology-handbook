"""G2, Chapter 4, fig:g2-04-peptide-and-gene. The start of the coding part of the human beta-globin gene (Ensembl, 2026),
with the amino acids, in the common and in the sickle cell form."""

from _g2_04 import BASE, CODE, HOT, SHADE, head, inch, say, tint  # noqa: F401
from bhb.figlib import BACK, figure

GROUPS = [("ATG", "Met"), ("GTG", "Val"), ("CAT", "His"), ("CTG", "Leu"), ("ACT", "Thr"), ("CCT", "Pro"), ("GAG", "Glu"), ("GAG", "Glu"), ("AAG", "Lys")]
STEP, WIDE, X = 0.555, 0.163, 0.32


def row(c, y, groups, new):
    for k, (codon, acid) in enumerate(groups):
        x = X + k * STEP
        for j, b in enumerate(codon):
            u = x + j * WIDE
            hot = new and k == 6 and j == 1
            c.rounded_rect(u, y, u + WIDE - 0.008, y + 0.22, 0.015, fill=BASE[b], color=HOT if hot else "ink", width=2.0 if hot else 0.6,
                           layer=1 if hot else 0)
            c.text((u + WIDE / 2 - 0.004, y + 0.11), r"\smash{" + b + r"}\vphantom{H}", gap=0)
        m = x + 1.5 * WIDE - 0.004
        c.segment((m, y - 0.02), (m, y - 0.12), color="muted", width=0.8)
        fill = HOT if new and k == 6 else "#E4E7EC" if k else "white"
        c.circle((m, y - 0.32), 0.19, fill=fill, color="ink" if k else SHADE, width=0.8)
        c.text((m, y - 0.32), r"\smash{" + acid + r"}\vphantom{H}", gap=0, color="white" if fill == HOT else "ink" if k else "muted")


@figure(
    "g2-04-peptide-and-gene",
    size=(5.3, 2.75),
    alt=(
        "Two rows of DNA letters in groups of three with the amino acid under each group: ATG Met, GTG Val, CAT His, CTG Leu, ACT "
        "Thr, CCT Pro, GAG Glu, GAG Glu, AAG Lys. In the lower row the seventh group reads GTG, and its amino acid is Val. A "
        "bracket marks the piece from Val 2 to Lys 9. Met 1 is pale."
    ))
def peptide_and_gene(c):
    inch(c)
    head(c, 0.0, 1.31, "A", pos="right")
    head(c, 0.0, 0.11, "S", pos="right")
    changed = [*GROUPS]
    changed[6] = ("GTG", "Val")
    row(c, 1.2, GROUPS, False)
    row(c, 0.0, changed, True)
    for k in range(9):
        c.text((X + k * STEP + 1.5 * WIDE, 1.56), rf"\strut {k + 1}", gap=0, color="muted")
    x0, x1, y = X + STEP + 0.04, X + 8 * STEP + 3 * WIDE - 0.04, -0.6
    c.path([(x0, y + 0.07), (x0, y), (x1, y), (x1, y + 0.07)], width=1.0)
    say(c, (x0 + x1) / 2, y - 0.16, "the piece that trypsin makes")
