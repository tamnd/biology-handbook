"""G1, Chapter 13, fig:meiotic-drive. A selfish element breaks the fair split. A normal heterozygote passes each

allele to half of its sex cells, two to two. A driving allele rigs its own meiosis, so it reaches almost all of the
sex cells and the other allele reaches almost none [@sandler1957; @burt2006].
"""

from _g1_13 import CODE, w  # noqa: F401
from bhb.figlib import figure

DARK = "accent"
PALE = "light"


def gamete(c, x, y, colour):
    c.circle((x, y), 0.26, color="ink", width=1.0, fill="white")
    c.circle((x, y), 0.12, color="ink", width=0.9, fill=colour)


@figure("g1-13-meiotic-drive", size=(w(0.9), 2.9), aspect="equal",
        alt="Two heterozygous parents side by side, each shown making four sex cells. The left parent is headed a fair"
            " split: two of its sex cells carry the dark allele and two carry the pale allele, two to two. The right"
            " parent is headed meiotic drive: the dark allele is a driving element, and it appears in all four sex"
            " cells while the pale allele appears in none or almost none. A label reads: a driving allele reaches far"
            " more than half of the sex cells, so the coin is no longer fair.")
def meiotic_drive(c):
    def parent(cx, cy, title, fills):
        c.circle((cx, cy), 0.5, color="ink", width=1.1, fill="white")
        c.circle((cx - 0.17, cy), 0.13, color="ink", width=0.9, fill=DARK)
        c.circle((cx + 0.17, cy), 0.13, color="ink", width=0.9, fill=PALE)
        c.text((cx, cy + 0.65), title, pos="above", size="footnotesize")
        xs = [cx - 1.2, cx - 0.4, cx + 0.4, cx + 1.2]
        gy = cy - 1.5
        for gx, fill in zip(xs, fills):
            c.segment((cx, cy - 0.5), (gx, gy + 0.3), color="muted", width=0.8)
            gamete(c, gx, gy, fill)

    parent(2.7, 4.3, "a fair split", [DARK, DARK, PALE, PALE])
    c.text((2.7, 2.2), "two dark : two pale", pos="below", size="footnotesize", color="mutedtext")

    c.segment((5.3, 1.65), (5.3, 5.2), color="light", width=0.8)

    parent(7.9, 4.3, "meiotic drive", [DARK, DARK, DARK, DARK])
    c.text((7.9, 2.2), "almost all dark", pos="below", size="footnotesize", color="mutedtext")

    c.text((5.3, 1.25), "a driving allele reaches far more than half of the sex cells,", pos="center",
           size="footnotesize")
    c.text((5.3, 0.85), "so the coin is no longer fair", pos="center", size="footnotesize")
