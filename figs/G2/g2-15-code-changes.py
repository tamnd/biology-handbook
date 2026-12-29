"""G2, Chapter 15, fig:g2-15-code-changes (section 1). In how many of the other tables each codon has another meaning."""

from _g2_15 import head, inch, rows, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.56
X0, CW, CH = 0.36, 1.23, 0.177
NAMES = dict(zip("ACDEFGHIKLMNPQRSTVWY", "Ala Cys Asp Glu Phe Gly His Ile Lys Leu Met Asn Pro Gln Arg Ser Thr Val Trp Tyr".split(), strict=True))


@figure("g2-15-code-changes", size=(W, H), aspect="equal",
        alt="A grid of the 64 codons, in four blocks of rows by the first letter and four columns by the second letter. Most fields are white. Thirteen are shaded and carry a number: UGA 15, UAG 10, UAA 8, "
            "AGA 8, AGG 8, AUA 5, CUG 3, AAA 3, and UUA, UCA, CUU, CUC and CUA 1 each. The three stop codons have a thick frame.")
def grid(c):
    inch(c, W, H)
    data = {r["codon"]: (r["standard"], int(r["tables_changed"])) for r in rows("code-tables", "codons.csv")}
    top = H - 0.24
    for j, b in enumerate("UCAG"):
        head(c, X0 + CW * (j + 0.5), H - 0.11, b)
    stops = []
    for i, a in enumerate("UCAG"):
        y0 = top - i * (4 * CH + 0.07)
        head(c, 0.14, y0 - 2 * CH, a)
        for j, b in enumerate("UCAG"):
            x = X0 + j * CW
            for k, d in enumerate("UCAG"):
                aa, n = data[a + b + d]
                y = y0 - (k + 1) * CH
                box = [(x, y), (x + CW - 0.05, y), (x + CW - 0.05, y + CH), (x, y + CH)]
                c.path(box, closed=True, fill=tint("accent", 0.88 - 0.60 * n / 15) if n else "white", color="muted", width=0.5)
                m = y + CH / 2
                say(c, x + 0.05, m, a + b + d, "right")
                say(c, x + 0.45, m, NAMES.get(aa, "stop"), "right")
                if n:
                    head(c, x + CW - 0.10, m, str(n), "left")
                if aa == "*":
                    stops.append(box)
    for box in stops:
        c.path(box, closed=True, color="ink", width=1.6)
    say(c, W - 0.02, 0.09, "bold numbers: in how many of the 26 other tables the codon has another meaning", "left")
