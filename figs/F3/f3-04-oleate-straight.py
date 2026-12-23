"""F3, Chapter 4, fig:oleate-straight. Two fatty acids at true size. Palmitate, on top, is saturated: a straight
zigzag that packs well. Oleate, below, has one cis double bond, and the chain bends there."""

from _f3_04 import w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM


@figure("f3-04-oleate-straight", size=(w(1), 2.3),
        alt="Two fatty-acid chains drawn as skeletal zigzags, one above the other. The top chain, palmitate, is a"
            " long straight zigzag with no double bond, labelled saturated, straight. The bottom chain, oleate, is"
            " the same kind of zigzag but with one cis double bond about halfway along, where the chain takes a"
            " clear bend, labelled one cis double bond, kinked. Both end on the left in a carboxyl group.")
def oleate_straight(c):
    top = mol.structure(c, "palmitate", at=(0.0, 1.4 * NM))
    bot = mol.structure(c, "oleate", at=(0.0, -1.9 * NM))
    c.text((top.box[1] + 1.0 * NM, 1.4 * NM), "palmitate: saturated, straight", pos="right")
    c.text((bot.box[1] + 1.0 * NM, -1.4 * NM), "oleate: one cis double bond, kinked", pos="right")
