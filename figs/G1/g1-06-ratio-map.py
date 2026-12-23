"""G1, Chapter 6, fig:ratio-map. One picture that reads each modified ratio back to a pathway. Every row starts from

the same four groups of the dihybrid cross, nine, three, three and one, and colours them to show which groups share a
phenotype; the sketch on the right names the pathway that fuses them that way.
"""

from _g1_06 import CODE, w  # noqa: F401
from bhb.figlib import figure

# three grouping colours, used only to show which groups share a phenotype
C1 = "#7C3A8D"
C2 = "#2F7D8C"
C3 = "#C0662B"

# per ratio: the colour of each of the four groups A_B_, A_bb, aaB_, aabb
ROWS = [
    ("9:7", [C1, C2, C2, C2], "both"),
    ("9:3:4", [C1, C2, C3, C3], "early"),
    ("12:3:1", [C1, C1, C2, C3], "blocker"),
    ("15:1", [C1, C1, C1, C2], "share"),
]
_COUNTS = [9, 3, 3, 1]


def _blocks(c, xb, y, colours):
    u, h = 0.16, 0.42
    x = xb
    for count, col in zip(_COUNTS, colours):
        wdt = count * u
        c.polygon([(x, y), (x + wdt, y), (x + wdt, y + h), (x, y + h)], fill=col, color="white", width=0.8)
        c.text((x + wdt / 2, y + h + 0.03), str(count), pos="above", size="scriptsize", color="mutedtext")
        x += wdt


def _both(c, x, y):
    for k in range(3):
        c.circle((x - 0.5 + 0.5 * k, y), 0.06, color="ink", width=0.8, fill="white")
    c.arrow((x - 0.4, y), (x - 0.1, y), color="muted", width=0.8)
    c.arrow((x + 0.1, y), (x + 0.4, y), color="muted", width=0.8)


def _early(c, x, y):
    c.circle((x - 0.5, y), 0.06, color="ink", width=0.8, fill="white")
    c.arrow((x - 0.4, y), (x + 0.4, y), color="muted", width=0.9)
    c.segment((x - 0.22, y - 0.12), (x - 0.02, y + 0.12), color="accent", width=1.2)
    c.segment((x - 0.22, y + 0.12), (x - 0.02, y - 0.12), color="accent", width=1.2)


def _blocker(c, x, y):
    c.arrow((x - 0.4, y), (x + 0.4, y), color="muted", width=0.9)
    c.arrow((x, y + 0.34), (x, y + 0.1), color="accent", width=1.0)
    c.segment((x - 0.12, y - 0.12), (x + 0.12, y + 0.12), color="accent", width=1.2)
    c.segment((x - 0.12, y + 0.12), (x + 0.12, y - 0.12), color="accent", width=1.2)


def _share(c, x, y):
    c.circle((x + 0.45, y), 0.06, color="ink", width=0.8, fill="white")
    c.arrow((x - 0.4, y + 0.22), (x + 0.3, y + 0.03), color="muted", width=0.8)
    c.arrow((x - 0.4, y - 0.22), (x + 0.3, y - 0.03), color="muted", width=0.8)


_SKETCH = {"both": _both, "early": _early, "blocker": _blocker, "share": _share}


@figure("g1-06-ratio-map", size=(w(1), 3.4), aspect="equal",
        alt="A table with four rows, one per ratio. Each row shows the ratio on the left, then the sixteen groups of"
            " the dihybrid cross drawn as four blocks of nine, three, three and one, coloured to show which groups"
            " share a phenotype, then a short pathway sketch on the right. Row one, nine to seven: the three and three"
            " and one are joined into one colour, and the pathway shows two steps both needed. Row two, nine to three"
            " to four: the a a B and a a b b groups share a colour, and the pathway shows an early recessive switch"
            " off. Row three, twelve to three to one: the nine and the A b b groups share a colour, and the pathway"
            " shows a dominant blocker. Row four, fifteen to one: every group but a a b b shares a colour, and the"
            " pathway shows two genes at one step.")
def ratio_map(c):
    ytop = 3.0
    dy = 0.85
    for k, (ratio, colours, sketch) in enumerate(ROWS):
        y = ytop - k * dy
        c.text((0.1, y + 0.2), ratio, pos="right", size="footnotesize")
        _blocks(c, 1.6, y, colours)
        _SKETCH[sketch](c, 5.5, y + 0.2)
