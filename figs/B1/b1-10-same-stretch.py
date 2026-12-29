"""B1, Chapter 10, fig:b1-10-same-stretch (section 2). The same place in six ribosomal RNAs, from the lined-up letters of the data set."""

from _b1_10 import DATA, SHADE, say, tt, w
from bhb.figlib import figure

W, H = w(1), 1.86
A, B = 719, 757
ROWS = [("Escherichia_coli", r"\textit{E. coli}"), ("Bacillus_subtilis", "hay bacillus"), ("Methanothermobacter_thermautotrophicus", "rod from the sludge"), ("Haloferax_volcanii", r"\textit{Haloferax}"),
        ("Saccharomyces_cerevisiae", "yeast"), ("Homo_sapiens", "human")]
X0, DX, DY = 1.40, 0.1005, 0.265


def letters():
    out, name = {}, None
    for line in open(DATA / "aligned.fasta", encoding="utf-8"):
        if line.startswith(">"):
            name = line[1:].split()[0]
            out[name] = ""
        else:
            out[name] += line.strip()
    return out


@figure("b1-10-same-stretch", size=(W, H), aspect="equal",
        alt="Six rows of letters below each other: E. coli, hay bacillus, the methane maker from the sludge, Haloferax, yeast and human. A long stretch in the middle, GUGCCAGC then "
            "A or C then GCCGCGGUAA, is nearly the same in all six rows and is shaded where all six letters agree. To the left the bacteria have GCUAACU and the others GGCAAG. To "
            "the right the letters differ between the three groups.")
def stretch(c):
    c.view(0, W, 0, H)
    seq = letters()
    rows = [seq[key][A:B].replace("T", "U") for key, _ in ROWS]
    top = H - 0.22
    for k in range(B - A):
        if len({r[k] for r in rows}) == 1 and rows[0][k] != "-":
            x = X0 + DX * k
            c.polygon([(x, top - 5.5 * DY), (x + DX + 0.004, top - 5.5 * DY), (x + DX + 0.004, top + 0.5 * DY), (x, top + 0.5 * DY)], fill=SHADE, color=None)
    for i, (_, name) in enumerate(ROWS):
        say(c, X0 - 0.06, top - DY * i, name, pos="left")
        for k, u in enumerate(rows[i]):
            tt(c, X0 + DX * (k + 0.5), top - DY * i, u)
