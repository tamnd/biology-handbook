"""G2, Chapter 15, fig:g2-15-table-1977 (section 4). Table 1 of Woese and Fox 1977 as a chart of our own."""

from _g2_15 import head, inch, say, shares, w
from bhb.figlib import figure, tint

W, H = w(1), 3.50
X0, CW, CH = 1.30, 0.304, 0.244
NAMES = ["yeast", "duckweed", "mouse", r"\textit{E. coli}", "green sulfur b.", r"\textit{Bacillus}", "diphtheria b.", "cyanobacterium", "chloroplast", "from sludge", "from cattle", "from the sea", "from mud"]


@figure("g2-15-table-1977", size=(W, H), aspect="equal",
        alt="A square table of 13 rows and 13 columns with the values of S in each field of the lower half, tinted from white for low to dark for high. Three dark blocks lie along the diagonal: rows 1 to 3, "
            "yeast, duckweed and mouse, with values from 0.29 to 0.36; rows 4 to 9, bacteria and the chloroplast, with 0.19 to 0.34; rows 10 to 13, the methane makers, with 0.24 to 0.51. All fields outside "
            "the blocks are pale, with values from 0.05 to 0.14.")
def table(c):
    inch(c, W, H)
    t = shares()
    top = H - 0.04
    for i, name in enumerate(NAMES):
        y = top - (i + 0.5) * CH
        say(c, 0.0, y, f"{i + 1}", "right")
        say(c, 0.24, y, name, "right")
        for j in range(i):
            x = X0 + j * CW
            v = t[i][j]
            k = max(0.0, min(1.0, (v - 0.05) / 0.32))
            c.path([(x, y - CH / 2), (x + CW, y - CH / 2), (x + CW, y + CH / 2), (x, y + CH / 2)], closed=True, fill=tint("accent", 0.97 - 0.60 * k), color="white", width=0.7)
            say(c, x + CW / 2, y, f"{v:.2f}")
        say(c, X0 + (i + 0.5) * CW, y, f"{i + 1}", color="muted")
    for a, b in ((0, 3), (3, 9), (9, 13)):
        step = [q for k in range(a, b) for q in ((X0 + k * CW, top - k * CH), (X0 + (k + 1) * CW, top - k * CH))]
        c.path([*step, (X0 + b * CW, top - b * CH), (X0 + a * CW, top - b * CH)], closed=True, color="ink", width=1.6)
    head(c, X0 + 3.4 * CW, top - 1.45 * CH, "eukaryotes", "right")
    head(c, X0 + 7.3 * CW, top - 4.8 * CH, "bacteria and", "right")
    head(c, X0 + 7.3 * CW, top - 5.6 * CH, "a chloroplast", "right")
    head(c, W - 0.02, top - 8.4 * CH, "methane makers", "left")
