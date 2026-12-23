"""F2, Chapter 4, fig:shape-gallery. Four small molecules, each with one central atom. Count the directions that the
electron pairs point, and the shape follows. Carbon dioxide is linear, water is bent, ammonia is a pyramid, methane
is a tetrahedron. Ball-and-stick models at true size."""

from _f2_04 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f2-04-shape-gallery", size=(w(1), 2.9),
        alt="Four ball-and-stick molecules in a row. Carbon dioxide: a grey carbon between two red oxygens in a"
            " straight line, labelled 2 directions, 0 lone pairs, linear, 180 degrees. Water: a red oxygen with two"
            " white hydrogens in a wide V, labelled 4 directions, 2 lone pairs, bent, 104.5 degrees. Ammonia: a blue"
            " nitrogen with three white hydrogens in a pyramid, labelled 4 directions, 1 lone pair, pyramid, 107"
            " degrees. Methane: a grey carbon with four white hydrogens, labelled 4 directions, 0 lone pairs,"
            " tetrahedral, 109.5 degrees.")
def shape_gallery(c):
    items = [
        ("carbon dioxide", r"\mathrm{CO_2}", "2 directions", "0 lone pairs", "linear", "180°"),
        ("water", r"\mathrm{H_2O}", "4 directions", "2 lone pairs", "bent", "104.5°"),
        ("ammonia", r"\mathrm{NH_3}", "4 directions", "1 lone pair", "pyramid", "107°"),
        ("methane", r"\mathrm{CH_4}", "4 directions", "0 lone pairs", "tetrahedral", "109.5°"),
    ]
    xs = [0.0, 1.5 * NM, 3.0 * NM, 4.5 * NM]
    for x, (name, formula, dirs, lone, shape, ang) in zip(xs, items, strict=True):
        mol.balls(c, name, at=(x, 0.0), sticks=True, letters=True)
        c.text((x, 0.42 * NM), formula, pos="above", math=True)
        for i, line in enumerate([dirs, lone, shape + ", " + ang]):
            c.text((x, -0.40 * NM - 0.26 * NM * i), line, pos="below")
