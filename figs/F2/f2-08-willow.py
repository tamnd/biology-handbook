"""F2, Chapter 8, fig:willow. Van Helmont's ledger: the tree gained about 74 kg while the soil lost only grams. At
one scale the loss of the soil is a sliver beside the gain of the tree."""

from _f2_08 import CODE, pot, tree, w, WOOD
from _f2_kit import lines
from bhb.figlib import figure, tint


@figure("f2-08-willow", size=(w(0.85), 2.4),
        alt="A ledger in pictures. On the left, a young willow of 5 kilograms in a pot with 200 kilograms of dry"
            " soil. In the middle, after five years, the willow weighs about 79 kilograms and the soil weighs about"
            " 200 kilograms still. To the right, two bars compare the change: the tree gained about 74 kilograms,"
            " drawn as a tall bar; the soil lost only a few tens of grams, drawn as a sliver next to it that is"
            " almost invisible at the same scale.")
def willow(c):
    # the ledger: the tree and its pot, at the start and after five years
    for x, high, title, words in ((0.42, 0.62, "start", r"willow 5 kg\\soil 200 kg"),
                                  (1.65, 1.35, "after five years", r"willow 79 kg\\soil 200 kg")):
        tree(c, x, 0.36, high, trunk=0.09)
        pot(c, x, 0)
        c.text((x, 1.78), title, pos="above")
        lines(c, (x, -0.05), words, pos="below")
    # the two bars of change at one scale: 74 kg is 1.6 inches, the loss of the soil a line
    base = 0.0
    c.polygon([(2.75, base), (3.2, base), (3.2, 1.6), (2.75, 1.6)], fill=tint("plastid", 0.5), width=1.0)
    c.polygon([(3.5, base), (3.95, base), (3.95, 0.02), (3.5, 0.02)], fill=WOOD, width=0.8)
    c.segment((2.6, base), (4.1, base), width=1.0)
    c.text((3.35, 1.78), "the change", pos="above")
    c.text((2.975, 0.8), "+74 kg")
    c.text((2.975, -0.05), "tree", pos="below")
    c.text((3.725, -0.05), "soil", pos="below")
    lines(c, (3.725, 0.08), r"lost a few\\tens of\\grams", pos="above")
