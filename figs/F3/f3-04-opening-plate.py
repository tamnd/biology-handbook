"""F3, Chapter 4, fig:opening-plate. Two fats, both long carbon chains. The top chain is straight and saturated,
the kind in butter, a solid. The bottom chain carries one cis double bond, the kind in olive oil, a liquid. One
bend in one place is the whole difference."""

from _f3_04 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-04-opening-plate", size=(w(1), 2.5),
        alt="Two fat molecules drawn as skeletal zigzags, one above the other. The top chain is a straight"
            " saturated chain, labelled solid, with a small block beside it. The bottom chain has one bend in the"
            " middle at a cis double bond, labelled liquid, with a drop beside it. A brace on the left reads both"
            " are fat. A note reads one bend is the whole difference.")
def opening_plate(c):
    top = mol.structure(c, "palmitate", at=(0.0, 2.3 * NM))
    bot = mol.structure(c, "oleate", at=(0.0, -2.3 * NM))

    # the right-hand labels, beside each chain
    c.text((top.box[1] + 1.2 * NM, 2.6 * NM), "a saturated chain", pos="right")
    c.text((top.box[1] + 1.2 * NM, 1.6 * NM), "solid", pos="right", color="membrane")
    c.text((bot.box[1] + 1.2 * NM, -1.6 * NM), "one cis double bond", pos="right")
    c.text((bot.box[1] + 1.2 * NM, -2.6 * NM), "liquid", pos="right", color="water")

    # a small block of butter by the top, a drop of oil by the bottom
    bx = top.box[0] - 2.6 * NM
    c.polygon([(bx - 0.9 * NM, 1.5 * NM), (bx + 0.9 * NM, 1.5 * NM),
               (bx + 0.9 * NM, 3.1 * NM), (bx - 0.9 * NM, 3.1 * NM)], color="membrane")
    dx = bot.box[0] - 2.6 * NM
    c.circle((dx, -2.3 * NM), 0.9 * NM, color="water")

    # the brace that joins them, far left
    lx = bx - 1.9 * NM
    c.brace((lx, 3.2 * NM), (lx, -3.2 * NM), "both are fat", math=False)

    c.text((0.0, -4.3 * NM), "one bend is the whole difference", pos="center")
