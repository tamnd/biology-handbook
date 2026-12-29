"""G2, Chapter 5, fig:g2-05-promoter-table. Eight promoters of the table, with the two boxes that agree best."""

from _g2_05 import BOX, CODE, DNA1, inch, rows, say  # noqa: F401
from bhb.figlib import BACK, figure, tint

SHOW = [("LEXA", "lexA"), ("RECA", "recA"), ("RRNAB_P1", "rrnAB P1"), ("TRP", "trp"), ("STR", "str"), ("TYRT", "tyrT"), ("LACP1", "lac P1"), ("THR", "thr")]
STEP, HIGH, LEFT = 0.0915, 0.235, 0.82
WORDS = ("TTGACA", "TATAAT")


@figure(
    "g2-05-promoter-table",
    size=(5.29, 2.95),
    alt=(
        "Eight rows of small letters, one row for each promoter: lexA, recA, rrnAB P1, trp, str, tyrT, lac P1 and thr. Each row runs from place -40 to place 5. In each row two groups of six letters lie on pale "
        "blue fields, one near place -35 and one near place -10. Letters that agree with the common words stand on darker fields. Below the rows stand the common words TTGACA and TATAAT."
    ))
def promoter_table(c):
    inch(c)
    table = {r["name"]: r for r in rows("promoters.csv")}

    def at(place):
        return LEFT + (place + 40 - (place > 0)) * STEP

    for k, (key, word) in enumerate(SHOW):
        r, y = table[key], -k * HIGH
        c.text((-0.02, y), r"\smash{" + (r"\textit{" + word + "}" if " " not in word else r"\textit{" + word.split()[0] + "} " + word.split()[1]) + r"}\vphantom{x}", pos="right", gap=0)
        s = r["sequence"]
        for i in range(10, 55):
            place = i - 50 if i < 50 else i - 49
            c.text((at(place), y), r"\smash{\texttt{" + s[i] + r"}}\vphantom{x}")
        for word6, first in zip(WORDS, (int(r["start35"]), int(r["start10"])), strict=True):
            c.path([(at(first) - 0.048, y - 0.095), (at(first + 5) + 0.048, y - 0.095), (at(first + 5) + 0.048, y + 0.095), (at(first) - 0.048, y + 0.095)], closed=True, fill=tint("dna", 0.86),
                   color=DNA1, width=0.5, layer=BACK)
            for j in range(6):
                if s[first + 50 + j] == word6[j]:
                    x = at(first + j)
                    c.path([(x - 0.045, y - 0.09), (x + 0.045, y - 0.09), (x + 0.045, y + 0.09), (x - 0.045, y + 0.09)], closed=True, fill=tint("dna", 0.62), color=None, layer=BACK)
    y = 0.3
    for p in (-35, -10, 1):
        c.text((at(p), y), f"${p}$" if p < 0 else "1")
        c.path([(at(p), y - 0.09), (at(p), y - 0.15)], width=0.8)
    c.text((at(-40) - 0.12, y), "place", pos="left", gap=0)
    y = -len(SHOW) * HIGH - 0.06
    c.path([(0, y + 0.17), (at(5) + 0.05, y + 0.17)], color="muted", width=0.7)
    c.text((-0.02, y), "common", pos="right", gap=0)
    for word6, first in zip(WORDS, (-35, -12), strict=True):
        for j, b in enumerate(word6):
            c.text((at(first + j), y), r"\smash{\texttt{\textbf{" + b + r"}}}\vphantom{x}")
    c.path([(at(-29) + 0.06, y), (at(-24) - 0.0, y)], color="muted", width=0.7)
    c.path([(at(-17) + 0.0, y), (at(-12) - 0.1, y)], color="muted", width=0.7)
    c.text(((at(-24) + at(-17)) / 2, y), "17 bases")
