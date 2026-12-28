"""F2, Chapter 4, fig:shape-gallery. Four small molecules, each with one central atom. Count the directions that the
electron pairs point, and the shape follows. Carbon dioxide is linear, water is bent, ammonia is a pyramid, methane
is a tetrahedron. Ball-and-stick models at true size."""

from _f2_04 import w
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f2-04-shape-gallery", size=(w(1), 2.2),
        alt="Four ball-and-stick molecules in a row. Carbon dioxide: a grey carbon between two red oxygens in a"
            " straight line, labelled 2 directions, 0 lone pairs, linear, 180 degrees. Water: a red oxygen with two"
            " white hydrogens in a wide V, labelled 4 directions, 2 lone pairs, bent, 104.5 degrees. Ammonia: a blue"
            " nitrogen with three white hydrogens in a pyramid, labelled 4 directions, 1 lone pair, pyramid, 107"
            " degrees. Methane: a grey carbon with four white hydrogens, labelled 4 directions, 0 lone pairs,"
            " tetrahedral, 109.5 degrees.")
def shape_gallery(c):
    items = [
        ("carbon dioxide", r"\mathrm{CO_2}", "2 directions", "0 lone pairs", "linear, 180°"),
        ("water", r"\mathrm{H_2O}", "4 directions", "2 lone pairs", "bent, 104.5°"),
        ("ammonia", r"\mathrm{NH_3}", "4 directions", "1 lone pair", "pyramid, 107°"),
        ("methane", r"\mathrm{CH_4}", "4 directions", "0 lone pairs", "tetrahedral, 109.5°"),
    ]
    for i, (name, formula, *facts) in enumerate(items):
        x = 0.5 * NM * i
        mol.balls(c, name, at=(x, 0.0), sticks=True, letters=True)
        c.text((x, 0.19 * NM), formula, pos="above", math=True)
        for k, line in enumerate(facts):
            c.text((x, -(0.22 + 0.075 * k) * NM), line)
