"""E1, Chapter 14, fig:e1-14-citrate-strip (05). How a copied piece puts the gene citT behind another switch."""

from _e1_14 import CODE, dna, gene, switch, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.5


def unit(c, x, y, on_before, s=1.0, name=True):
    """One copied piece from x: the gene citT and, at its end, the switch of rnk. `on_before` says whether the switch
    in front of citT is on."""
    gene(c, x, x + 0.62 * s, y, h=0.15, fill="accent" if on_before else tint("accent", 0.85))
    if name:
        c.text((x + 0.31 * s, y), "\\textit{citT}", color="white" if on_before else "ink")
    switch(c, x + 0.95 * s, y, on=True)


@figure("e1-14-citrate-strip", size=(W, H), aspect="equal",
        alt="Three panels. Panel a, before: a line of DNA with a round switch marked off in air, followed by the gene"
            " citT, and farther right the gene rnk with its own switch marked on in air. Panel b, the accident: the"
            " piece from citT to the switch of rnk is there twice, so the second citT lies behind the switch that is on"
            " in air. Panel c, more copies: the same piece four times in a row, with four proteins in the membrane of a"
            " cell that let citrate in.")
def citrate(c):
    c.view(0, W, 0, H)
    y = 2.88
    c.text((0.02, y + 0.46), "(a)~~before", pos="right", gap=0, color="mutedtext")
    dna(c, 0.05, 3.0, y)
    switch(c, 0.35, y, on=False)
    unit(c, 0.65, y, False)
    gene(c, 1.95, 2.45, y, h=0.15, fill="white")
    c.text((2.2, y), "\\textit{rnk}")
    c.text((0.42, y - 0.28), "off in air", color="mutedtext")
    c.text((1.63, y - 0.28), "on in air", color="mutedtext")
    y = 1.8
    c.text((0.02, y + 0.46), "(b)~~the accident", pos="right", gap=0, color="mutedtext")
    dna(c, 0.05, 4.2, y)
    switch(c, 0.35, y, on=False)
    unit(c, 0.65, y, False)
    unit(c, 1.87, y, True)
    gene(c, 3.17, 3.67, y, h=0.15, fill="white")
    c.text((3.42, y), "\\textit{rnk}")
    for x0, words in ((0.65, "the piece"), (1.87, "its copy")):
        c.path([(x0, y - 0.24), (x0, y - 0.3), (x0 + 1.06, y - 0.3), (x0 + 1.06, y - 0.24)], color="muted", width=0.8)
        c.text((x0 + 0.53, y - 0.44), words, color="mutedtext")
    y = 0.62
    c.text((0.02, y + 0.46), "(c)~~more copies", pos="right", gap=0, color="mutedtext")
    dna(c, 0.05, 3.62, y)
    switch(c, 0.2, y, on=False, r=0.07)
    for k in range(4):
        x = 0.35 + 0.7 * k
        gene(c, x, x + 0.42, y, h=0.12, fill="accent" if k else tint("accent", 0.85))
        switch(c, x + 0.55, y, on=True, r=0.07)
    gene(c, 3.17, 3.45, y, h=0.12, fill="white")
    # the cell with four proteins in its membrane
    x0, x1, y0, y1 = 4.05, 5.15, 0.18, 0.98
    c.rounded_rect(x0, y0, x1, y1, 0.3, color="ink", width=1.3, fill=tint("ink", 0.95))
    for k in range(4):
        x = 4.24 + 0.24 * k
        gene(c, x - 0.045, x + 0.045, y1, h=0.09, fill="accent", width=0.6)
        c.path([(x, y1 + 0.3), (x, y1 - 0.28)], color="ink", width=0.8, arrow="->")
    c.text((4.6, y1 + 0.42), "citrate")
    c.text((4.6, 0.42), "cell", color="mutedtext")
