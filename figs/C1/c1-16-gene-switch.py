"""C1, Chapter 16, fig:gene-switch. The mechanism strip of mech:gene-switch in Section 2: a gene switched on and off,
step by step. Schematic, not to scale. Five panels, one for each numbered step. The panels are narrow, so each carries
one short caption and tells the rest by its glyphs and the chapter colours (a lit gold gene, a grey off gene)."""

from bhb.figlib import figure, tint

import _c1_16 as k

CODE = "C1"
PANELS = 5      # one panel for each numbered step of mech:gene-switch, for the K011 check


def switch_box(p, x, state="plain"):
    col = {"plain": "ink", "on": k.LIT, "off": k.OFF}[state]
    p.rounded_rect(x - 0.18, -0.1, x + 0.18, 0.1, 0.04, color=col, width=0.9,
                   fill="#EFEFEA" if state == "plain" else k.pale(col, 0.6))


def three_bars(p, cx, states=("on", "off", "on"), w=0.22, gap=0.3):
    for i, s in enumerate(states):
        k.gene_bar(p, cx - gap + i * gap, -0.07, w, 0.12, state=s)


@figure("c1-16-gene-switch", size=(4.4, 2.0), panels=5,
        alt="Five panels. One: a stretch of DNA with a gene and a short switch beside it. Two: two proteins bind the "
            "switch, one gold for on and one grey for off, and the gene lights up. Three: a cell holds a set of these "
            "proteins, its on genes lit, which fix its kind. Four: the cell divides and both daughters keep the same "
            "settings. Five: a master protein flips many switches at once and the cell takes a new path.")
def gene_switch(*panels):
    p1, p2, p3, p4, p5 = panels
    # 1. a switch beside a gene on the DNA
    k.strand(p1, -0.75, 0.75, 0.0)
    switch_box(p1, -0.32)
    k.gene_bar(p1, 0.1, -0.1, 0.42, 0.18, state="plain")
    p1.caption = "switch"
    # 2. proteins bind the switch; the gene lights up
    k.strand(p2, -0.75, 0.75, 0.0)
    switch_box(p2, -0.32, state="on")
    k.gene_bar(p2, 0.1, -0.1, 0.42, 0.18, state="on")
    p2.circle((-0.5, 0.52), 0.15, color=k.LIT, width=0.9, fill=k.pale(k.LIT, 0.4))
    p2.circle((-0.12, 0.52), 0.15, color=k.OFF, width=0.9, fill=tint(k.OFF, 0.6))
    p2.arrow((-0.4, 0.35), (-0.32, 0.12), color=k.LIT, width=0.8)
    p2.caption = "bind"
    # 3. a cell holds a set of proteins; its on genes fix its kind
    k.cell(p3, (0, 0.0), 0.72, kind=k.COMMIT, seed=3, nucleus=False)
    three_bars(p3, 0.0)
    for dx, dy in ((-0.42, 0.4), (0.08, 0.44), (0.4, 0.3)):
        p3.circle((dx, dy), 0.09, color=k.LIT, width=0.7, fill=k.pale(k.LIT, 0.4))
    p3.caption = "kind"
    # 4. the cell divides; both daughters keep the settings
    for cx in (-0.9, 0.9):
        k.cell(p4, (cx, 0.0), 0.55, kind=k.COMMIT, seed=4, nucleus=False)
        three_bars(p4, cx, w=0.16, gap=0.26)
    p4.arrow((-0.3, 0.0), (0.3, 0.0), color="ink", width=0.9, both=True)
    p4.caption = "copied"
    # 5. a master protein flips many switches; a new path
    p5.circle((-0.62, 0.0), 0.22, color="accent", width=1.1, fill=tint("accent", 0.6))
    for y in (0.42, 0.0, -0.42):
        p5.arrow((-0.4, 0.0), (0.12, y), color="accent", width=0.7)
        k.gene_bar(p5, 0.22, y - 0.06, 0.4, 0.12, state="on")
    p5.caption = "master"
