"""M1, Chapter 12, fig:m1-12-opening-plate. The three enzymes of the chapter at one scale: chymotrypsin (4CHA), lysozyme
with three sugar units (1HEW) and carbonic anhydrase II (2CBA)."""

import numpy as np
from _m1_12 import MINUS, PLUS, POLAR, SUB, A, facing, fold, load, middle, sticks
from bhb.figlib import bio, figure

TONE = {"HIS": PLUS, "ASP": MINUS, "GLU": MINUS, "SER": POLAR, "NAG": SUB}


def side(c, atoms, put, chain, number, kind, **kw):
    sticks(c, lambda n: put(atoms[chain, number, n]), kind, TONE[kind], **kw)


@figure("m1-12-opening-plate", size=(5.29, 2.5), panels=3, share=True, ratios=(1, 1, 1),
        alt="Three proteins drawn as ribbons at one scale, each with a few side chains picked out as sticks. Panel"
            " a, chymotrypsin: two barrels of strands, with a serine, a histidine and an aspartate between them."
            " Panel b, lysozyme: a rounded fold with a chain of three sugar units in the cleft at its top, and a"
            " glutamate and an aspartate farther down the cleft. Panel c, carbonic anhydrase: a broad sheet of"
            " strands with a zinc ion in the middle, held by three histidines. A bar marks two nanometres.")
def draw(one, two, three):
    atoms, chains = load("4CHA")
    ca = {ch["first"] + i: np.array(p) for ch in chains for i, p in enumerate(ch["ca"])}
    halves = [np.mean([p for n, p in ca.items() if lo <= n <= hi], axis=0) for lo, hi in ((27, 112), (133, 230))]
    front = atoms["C", 195, "OG"] - middle("4CHA")
    turn = facing(np.zeros(3), front, np.cross(front, halves[1] - halves[0]))
    atoms, put = fold(one, "4CHA", turn)
    side(one, atoms, put, "B", 102, "ASP")
    side(one, atoms, put, "B", 57, "HIS")
    side(one, atoms, put, "C", 195, "SER")
    one.caption = "chymotrypsin"

    atoms, _ = load("1HEW")
    sugar = [np.mean([p for k, p in atoms.items() if k[:2] == ("B", n)], axis=0) for n in (1, 2, 3)]
    up = np.mean(sugar, axis=0) - middle("1HEW")
    turn = facing(np.zeros(3), np.cross(sugar[2] - sugar[0], up), up)
    atoms, put = fold(two, "1HEW", turn)
    for n in (1, 2, 3):
        side(two, atoms, put, "B", n, "NAG", marks=False)
    side(two, atoms, put, "A", 35, "GLU")
    side(two, atoms, put, "A", 52, "ASP")
    two.caption = "lysozyme"

    atoms, _ = load("2CBA")
    zinc = atoms["A", 262, "ZN"]
    front = zinc - np.mean([atoms["A", n, "CA"] for n in (94, 96, 119)], axis=0)
    turn = facing(np.zeros(3), front, np.array([0.0, 0.0, 1.0]))
    atoms, put = fold(three, "2CBA", turn)
    for n in (94, 96, 119):
        side(three, atoms, put, "A", n, "HIS")
    three.point(put(zinc), color="ink", r=3.2)
    bio.scale_bar(three, (0, -28 * A), 20 * A)
    three.caption = "carbonic anhydrase"
