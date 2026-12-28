"""C1, Chapter 3, fig:two-plans. A bacterium, an animal cell and a plant cell at one scale. Lengths in micrometres."""

import numpy as np

import _c1_03 as k
from _c1_kit import Part, inches
from bhb.figlib import FULL, bio, figure

CODE = "C1"

ROD = 2.0        # Escherichia coli, about 2 micrometres long (volkmer2011)
WIDE = 15.0      # an animal or a plant cell, 10 to 20 micrometres wide (Section 4)
BAR = 10.0


@figure("c1-03-two-plans", size=(FULL, 3.3),
        alt="Three cells at one scale with a 10 micrometre bar. Left and small: a rod bacterium with a wall, a free "
            "loop of DNA and grains of ribosomes. Middle: a round animal cell with a rust-red nucleus, mitochondria, "
            "rough ER, Golgi and lysosomes. Right: a box-shaped plant cell with a thick wall, a rust-red nucleus, "
            "mitochondria, green chloroplasts and one large pale vacuole. The shared parts carry the same colours.")
def two_plans(c):
    assert ROD == 2.0 and 10 <= WIDE <= 20 and BAR == 10.0
    inches(c, FULL, 3.3)
    s = 0.115                                       # inches for one micrometre
    at = {"bacterium": (0.46, 1.72), "animal cell": (2.02, 1.72), "plant cell": (4.1, 1.72)}
    p = {name: Part(c, q, s) for name, q in at.items()}
    rb = k.draw_bacterium(p["bacterium"], (0, 0), ROD, 1.0, seed=1, flagella=1)
    ra = k.draw_animal(p["animal cell"], (0, 0), WIDE / 2, seed=2)
    rp = k.draw_plant(p["plant cell"], (0, 0), WIDE / 2, WIDE / 2, seed=4)
    for where, spots, name, words, q, pos in (
        ("bacterium", rb, "DNA", "free DNA", (0.46, 2.12), "above"),
        ("animal cell", ra, "nucleus", "nucleus", (1.6, 2.78), "above"),
        ("animal cell", ra, "mitochondrion", "mitochondrion", (2.7, 2.78), "above"),
        ("animal cell", ra, "Golgi", "Golgi", (1.6, 0.66), "below"),
        ("animal cell", ra, "rough ER", "rough ER", (2.7, 0.66), "below"),
        ("plant cell", rp, "nucleus", "nucleus", (3.8, 2.78), "above"),
        ("plant cell", rp, "chloroplast", "chloroplast", (4.75, 2.78), "above"),
        ("plant cell", rp, "vacuole", "vacuole", (4.5, 0.66), "below"),
    ):
        c.segment(q, np.array(at[where]) + s * np.array(spots[name]), color="muted", width=0.5)
        c.text(q, words, pos=pos, gap=1.5)
    c.text((0.46, 1.6), "bacterium", pos="below")
    c.text((2.02, 0.06), "animal cell", pos="above")
    c.text((4.1, 0.06), "plant cell", pos="above")
    bio.scale_bar(c, (0.02, 0.28), BAR * s, text="10 µm")
