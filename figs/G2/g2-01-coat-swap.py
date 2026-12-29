"""G2, Chapter 1, fig:g2-01-coat-swap (section 5). Mixed viruses of 1957: the new coat follows the RNA."""

from _g2_01 import GREY, head, inch, leaf, rod, say, w
from bhb.figlib import figure

W, H = w(1), 2.86


@figure("g2-01-coat-swap", size=(W, H), aspect="equal",
        alt="Two rows. Row 1: RNA of strain A in light grey and a coat of strain B with dots are joined to a rod. An arrow leads to a leaf with patches. The new rods have RNA of strain A and a "
            "plain coat of strain A. Row 2: RNA of strain B and a plain coat of strain A are joined to a rod. After the leaf the new rods have RNA of strain B and a dotted coat of strain B. In "
            "both rows the coat of the new rods follows the RNA.")
def swap(c):
    inch(c, W, H)
    head(c, 0.80, H - 0.12, "mixed virus")
    head(c, 2.63, H - 0.12, "leaf")
    head(c, 4.42, H - 0.12, "its offspring")
    c.path([(0, 1.32), (W, 1.32)], color="muted", width=0.5)
    for y, rna, name, coat in ((2.02, GREY, "A", "B"), (0.64, "rna", "B", "A")):
        rod(c, 0.44, y, 1.04, 0.30, dotted=coat == "B", rna=rna, bare=0.40)
        say(c, 0.80, y + 0.32, f"RNA of {name}")
        say(c, 0.80, y - 0.34, f"coat of {coat}")
        c.arrow((1.64, y), (1.92, y), color="ink", width=1.4)
        leaf(c, 2.70, y, 1.06)
        c.arrow((3.36, y), (3.64, y), color="ink", width=1.4)
        for d in (-0.20, 0.20):
            rod(c, 4.12, y + d * 0.92, 1.04, 0.26, dotted=name == "B", rna=rna, bare=0.30)
        say(c, 4.42, y + 0.45, f"RNA of {name}")
        say(c, 4.42, y - 0.47, f"coat of {name}")
