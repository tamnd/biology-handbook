"""F3, Chapter 2, fig:f3-02-ethanol-ladder. Ethanol on three rungs: every atom, the condensed line and the skeletal
line."""

from _f3_kit import CODE, Mol, chem, go, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-ethanol-ladder", size=(5.29, 1.7),
        alt="Ethanol drawn three ways, left to right, joined by two arrows. On the left, every atom: two carbon"
            " letters C and one oxygen letter O in a row, with lines to all six hydrogen letters H, three on the"
            " first carbon, two on the second, one on the oxygen. An arrow labelled hide the H on carbon points to"
            " the middle, the condensed line CH3CH2OH. A second arrow labelled hide the carbon letters points to"
            " the right, the skeletal frame: a short bent line with an OH at one end and no letters on the"
            " carbons.")
def ethanol_ladder(c):
    inch(c)
    Mol(c, (0.42, 0), "C1:C 0,0; C2:C C1 0; O C2 0; H6:H O 0; H1:H C1 180; H2:H C1 90; H3:H C1 -90; H4:H C2 90; H5:H C2 -90",
        b=0.36, hi="O H6 O-H6")
    go(c, 1.72, 2.3, 0, over="hide the H|on carbon")
    chem(c, (2.92, 0), "CH3CH2OH")
    go(c, 3.54, 4.12, 0, over="hide the|carbon letters")
    Mol(c, (4.32, -0.08), "C1 0,0; C2 C1 30; O:OH C2 -30", b=0.36, hi="O C2-O", width=1.2)
    for x, words in ((0.78, "every atom"), (2.92, "condensed"), (4.68, "skeletal")):
        c.text((x, -0.72), words, pos="center", color="muted")
