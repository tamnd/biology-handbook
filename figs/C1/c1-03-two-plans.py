"""C1, Chapter 3, fig:two-plans. A bacterium, an animal cell and a plant cell at one scale. Lengths in micrometres."""

from bhb.figlib import FULL, bio, figure

import _c1_03 as k

CODE = "C1"

ROD = 2.0        # Escherichia coli, about 2 micrometres long (volkmer2011)
WIDE = 15.0      # an animal or a plant cell, 10 to 20 micrometres wide (Section 4)
BAR = 10.0


def tag(c, at, target, words, pos):
    """A label with a thin grey leader to the part it names."""
    c.segment(at, target, color="muted", width=0.4)
    c.text(at, words, pos=pos)


@figure("c1-03-two-plans", size=(FULL, 3.0),
        alt="Three cells at one scale with a 10 micrometre bar. Left and small: a rod bacterium with a wall, a free "
            "loop of DNA and grains of ribosomes. Middle: a round animal cell with a rust-red nucleus, mitochondria, "
            "rough ER, Golgi and lysosomes. Right: a box-shaped plant cell with a thick wall, a rust-red nucleus, "
            "mitochondria, green chloroplasts and one large pale vacuole. The shared parts carry the same colours.")
def two_plans(c):
    assert ROD == 2.0 and 10 <= WIDE <= 20 and BAR == 10.0
    rb = k.draw_bacterium(c, (2.4, 0), ROD, 1.0, seed=1, flagella=1)
    ra = k.draw_animal(c, (19, 0.5), WIDE / 2, seed=2)
    rp = k.draw_plant(c, (41, 0.5), WIDE / 2, WIDE / 2, seed=4)
    for x, name in ((2.4, "bacterium"), (19, "animal cell"), (41, "plant cell")):
        c.text((x, -9.2), name, pos="below")
    tag(c, (2.4, 5.0), rb["DNA"], "free DNA", "above")
    tag(c, (10.0, 8.5), ra["nucleus"], "nucleus", "above")
    tag(c, (26.5, 6.5), ra["mitochondrion"], "mitochondrion", "right")
    tag(c, (12.0, -7.5), (16.5, -3.0), "rough ER", "below")
    tag(c, (22.5, -8.0), (19.2, -4.0), "Golgi", "below")
    tag(c, (49.0, 6.0), rp["nucleus"], "nucleus", "right")
    tag(c, (49.0, -1.5), rp["chloroplast"], "chloroplast", "right")
    tag(c, (33.0, -8.0), rp["vacuole"], "vacuole", "below")
    bio.scale_bar(c, (19 - BAR / 2, -11.6), BAR)
