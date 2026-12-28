"""L5, Chapter 12, fig:l5-12-clumped (04-plants-in-clumps.md). The trees of two species in each of the 50 hectares of the
forest plot of Barro Colorado Island, census of 1982 [@condit2002]."""

from _l5_12 import BROSIMUM, CODE, GREEN, GUSTAVIA, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.4
CW, CH, X0 = 0.465, 0.232, 0.42


@figure("l5-12-clumped", size=(W, H), aspect="equal",
        alt="Two tables of one forest plot, with rows 1 to 5 and columns A to J. Each cell is one hectare and holds a"
            " count of trees. Upper table, Gustavia superba: most cells hold 1 to 15 trees, but G1 holds 247 and its"
            " neighbour H1 holds 63. Lower table, Brosimum alicastrum: all cells hold 0 to 8 trees.")
def clumped(c):
    c.view(0, W, 0, H)
    for top, name, table, heavy in ((2.97, "\\textit{Gustavia superba}, 644 trees", GUSTAVIA, 70), (1.27, "\\textit{Brosimum alicastrum}, 188 trees", BROSIMUM, 70)):
        c.text((X0, top + 0.3), "\\strut " + name, pos="right")
        for k in range(10):
            c.text((X0 + CW * (k + 0.5), top + 0.1), "\\strut " + "ABCDEFGHIJ"[k], color="mutedtext")
        for r, row in enumerate(table):
            y = top - CH * (r + 1)
            c.text((X0 - 0.14, y + CH / 2), f"\\strut {r + 1}", color="mutedtext")
            for k, n in enumerate(row):
                x = X0 + CW * k
                shade = 1 - 0.62 * min(1, n / heavy) ** 0.6
                c.polygon([(x, y), (x + CW, y), (x + CW, y + CH), (x, y + CH)], fill=tint(GREEN, shade), color="muted", width=0.5)
                c.text((x + CW / 2, y + CH / 2), f"\\strut {n}")
