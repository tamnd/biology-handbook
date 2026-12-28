"""F2, Chapter 13, fig:blood-buffer. The lungs set the acidity of the blood by how much carbon dioxide they remove."""

from _f2_13 import BLOOD, CELL, CODE, OVAL, WALL, lungs, muscle, w
from bhb.figlib import figure

CHAIN = (r"\mathrm{CO_2}{+}\mathrm{H_2O}{\rightleftharpoons}\mathrm{H_2CO_3}{\rightleftharpoons}"
         r"\mathrm{H^+}{+}\mathrm{HCO_3^-}")


@figure("f2-13-blood-buffer", size=(w(1), 3.0),
        alt="Two panels joined by a blood vessel. In the left panel, labelled in the tissues, a muscle pours carbon"
            " dioxide into the blood; the chain carbon dioxide plus water to carbonic acid to hydrogen ion plus"
            " hydrogencarbonate is drawn with a large right-pointing arrow and a note more hydrogen ions, more"
            " acidic. In the right panel, labelled in the lungs, carbon dioxide leaves the blood into a breath of"
            " air; the same chain is drawn with a large left-pointing arrow and a note fewer hydrogen ions, less"
            " acidic. A label reads the lungs set the acidity by how much carbon dioxide they remove.")
def blood_buffer(c):
    x0, x1 = -1.3, 3.96
    c.polygon([(x0, -0.2), (x1, -0.2), (x1, 0.2), (x0, 0.2)], fill=BLOOD, color=None)
    for y in (-0.2, 0.2):
        c.segment((x0, y), (x1, y), color=WALL, width=1.6)
    for x, y in ((-1.05, 0.05), (-0.6, -0.08), (0.62, 0.07), (1.08, -0.06), (1.62, 0.07), (2.1, -0.07), (3.2, 0.06), (3.68, -0.05)):
        c.polygon([(x + 0.13 * a, y + 0.055 * b) for a, b in OVAL], fill=CELL, color=None)
    for x, title in ((0, "in the tissues"), (2.66, "in the lungs")):
        c.text((x, 1.25), title, pos="above")
    muscle(c, -0.1, 0.9)
    c.text((-1.28, 0.62), "muscle", pos="right")
    lungs(c, 2.66, 0.77)
    c.arrow((0.05, 0.6), (0.05, 0.02), color="accent", width=1.8)
    c.label((0.13, 0.42), r"\mathrm{CO_2}\ \text{in}", pos="right", color="accent")
    c.path([(2.4, 0.02), (2.4, 0.3)], color="accent", width=1.8, arrow="->")
    c.path([(2.72, 1.0), (2.8, 1.17), (3.15, 1.1)], color="accent", width=1.8, arrow="->")
    c.label((3.19, 1.08), r"\mathrm{CO_2}\ \text{out}", pos="right", color="accent")
    for x, k, words in ((0, 1, r"more H$^+$, more acidic"), (2.66, -1, r"fewer H$^+$, less acidic")):
        c.label((x, -0.32), CHAIN, pos="below")
        c.arrow((x - 0.8 * k, -0.68), (x + 0.8 * k, -0.68), width=2.4)
        c.text((x, -0.77), words, pos="below")
    c.path([(1.33, -0.34), (1.33, -0.92)], color="muted", width=0.8, dash="dotted")
    c.text((1.33, -1.05), r"the lungs set the acidity by how much CO$_2$ they remove", pos="below", color="accent")
