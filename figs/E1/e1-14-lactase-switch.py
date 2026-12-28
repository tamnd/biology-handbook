"""E1, Chapter 14, fig:e1-14-lactase-switch (04). Four changed letters in the switch of the lactase gene.

The places are those of Enattah and co-workers (2002) and Tishkoff and co-workers (2007)."""

from _e1_14 import CODE, dna, gene, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.45
MARKS = [(14010, False), (13915, False), (13910, True), (13907, False)]


@figure("e1-14-lactase-switch", size=(W, H), aspect="equal",
        alt="A line of DNA with two boxes, the neighbouring gene on the left and the lactase gene on the right, about"
            " 14,000 letters apart from the marked place to the start of the lactase gene. A small stretch inside the"
            " neighbouring gene is drawn larger above. On it four short marks show the changed letters, at 14,010,"
            " 13,915, 13,910 and 13,907 letters before the start of the lactase gene. The mark at 13,910 has the label"
            " Europe, and the other three share the label East Africa.")
def lactase(c):
    c.view(0, W, 0, H)
    low = 0.55
    dna(c, 0.05, W - 0.05, low)
    gene(c, 0.35, 2.35, low, h=0.16, fill=tint("ink", 0.88))
    c.text((0.92, low), "neighbour")
    gene(c, 3.95, 4.95, low, h=0.16, fill=tint("ink", 0.7))
    c.text((4.45, low), "lactase")
    gene(c, 1.62, 1.78, low, h=0.16, fill="accent")
    c.polygon([(1.62, low + 0.16), (0.35, 1.42), (4.95, 1.42), (1.78, low + 0.16)], fill=tint("ink", 0.95), color=None)
    c.segment((1.62, low + 0.16), (0.35, 1.42), color="muted", width=0.7)
    c.segment((1.78, low + 0.16), (4.95, 1.42), color="muted", width=0.7)
    top = 1.55
    gene(c, 0.35, 4.95, top, h=0.13, fill=tint("accent", 0.85))
    for x, (place, europe) in zip((0.95, 2.35, 3.2, 4.05), MARKS):
        c.segment((x, top - 0.13), (x, top + 0.2), color="accent" if europe else "ink", width=2.2)
        c.text((x, top + 0.3), f"{place:,}".replace(",", "{,}"), color="accent" if europe else "ink")
    c.text((3.2, 2.22), "Europe", color="accent")
    c.text((1.65, 2.22), "East Africa")
    c.text((4.45, 2.22), "East Africa")
    c.path([(1.7, 0.2), (3.93, 0.2)], color="muted", width=0.9, arrow="<->")
    c.text((2.82, 0.07), "about 14{,}000 letters", pos="center", color="mutedtext")
