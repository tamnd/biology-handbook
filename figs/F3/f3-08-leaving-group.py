"""F3, Chapter 8, fig:f3-08-leaving-group. Good leaving groups are weak bases; strong bases are poor leaving groups."""

from _f3_kit import CODE, Mol, inch, lines, tick  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-leaving-group", size=(5.18, 3.1),
        alt="Two columns under a single rule, good leaving groups on the left and poor leaving groups on the"
            " right. On the left, three entries, each a formula with a tick: iodide I minus, labelled a very weak"
            " base; a phosphate group O P O three, labelled charge spread by resonance; and a neutral thioether,"
            " the leaving group of SAM, labelled leaves without a charge. On the right, two entries, each a"
            " formula with a cross: hydroxide O H minus, labelled a strong base; and amide N H two minus, labelled"
            " a strong base. A heading over the two columns reads the weaker the base, the better it leaves. A"
            " note under the right column reads these leave only after they are changed into something weaker.")
def leaving_group(c):
    inch(c)
    c.text((2.55, 1.3), "the weaker the base, the better it leaves", pos="center", color="accent")
    for x, words, good in ((0.05, "good leaving groups", True), (2.95, "poor leaving groups", False)):
        c.segment((x - 0.05, 0.82), (x + 2.25 - 0.1 * (x > 1), 0.82), color="light", width=0.8)
        c.text((x + 0.2, 0.98), words, pos="right", gap=0)
        tick(c, (x + 0.03, 0.98), 0.075, good=good)
    m = Mol(c, (0.5, 0.52), "I:I- 0,0")
    m.lone("I", 0, 90, 180, 270)
    lines(c, (1.12, 0.52), "a very|weak base", pos="right", align="left", gap=0)
    m = Mol(c, (0.5, -0.2), "P:P 0,0; O1:O P 90 =; O2:O- P 0; O3:O- P 270; O4:HO P 180", b=0.32, width=1.2)
    lines(c, (1.12, -0.2), "charge spread|by resonance", pos="right", align="left", gap=0)
    m = Mol(c, (0.5, -0.98), "S:S 0,0; A:H3C S 210; B:R S -30", b=0.36, width=1.2)
    m.lone("S", 55, 125)
    lines(c, (1.12, -1.05), "leaves without|a charge", pos="right", align="left", gap=0)
    m = Mol(c, (3.3, 0.45), "O:HO- 0,0")
    m.lone("O", 90, 270)
    c.text((3.85, 0.45), "a strong base", pos="right", gap=0)
    m = Mol(c, (3.27, -0.15), "N:H2N- 0,0")
    m.lone("N", 90, 270)
    c.text((3.85, -0.15), "a strong base", pos="right", gap=0)
    lines(c, (4.0, -0.72), "these leave only after|they are changed into|something weaker", pos="center", color="muted")
