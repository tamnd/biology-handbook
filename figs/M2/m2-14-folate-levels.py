"""M2, Chapter 14, fig:m2-14-folate-levels. One carbon on tetrahydrofolate in three states, where it comes from and goes."""

from _m2_14 import chem, inch, lines
from _m2_map import square
from bhb.figlib import figure, tint

ROWS = [(2.5, "CHO", "as in formate"), (1.35, "CH2", "as in formaldehyde"), (0.2, "CH3", "as in methanol")]


@figure(
    "m2-14-folate-levels",
    size=(5.3, 3.4),
    alt=(
        "Three holders named THF, one below the other. The top one carries CHO, as in formate; the middle one CH2, as in"
        " formaldehyde; the bottom one CH3, as in methanol. A double arrow joins the top and the middle, a single arrow leads"
        " from the middle to the bottom, each with one square for NADPH. From the left, formate gives its carbon to the top and"
        " serine to the middle, and serine becomes glycine. To the right, the top gives C2 and C8 of a purine, the middle the"
        " methyl group of thymine, the bottom the methyl group of methionine, and from there S-adenosylmethionine."
    ))
def levels(c):
    inch(c)
    for y, group, words in ROWS:
        c.rounded_rect(1.72, y - 0.17, 2.3, y + 0.17, 0.05, fill=tint("muted", 0.82), color="muted", width=1.0)
        c.label((2.01, y), r"\mathrm{THF}", pos="center")
        c.segment((2.3, y), (2.47, y), width=1.2)
        c.circle((2.7, y), 0.23, n=48, fill="accent", color="accent", width=0.8)
        chem(c, (2.7, y), group, color="white")
        c.text((2.25, y - 0.32), words)
    for a, b, tip in ((2.04, 1.62, "<->"), (0.89, 0.47, "->")):
        c.path([(2.2, a), (2.2, b)], width=1.5, arrow=tip)
        square(c, (2.42, (a + b) / 2), cut=True, r=0.07)
    # where the carbon comes from
    c.text((0.42, 2.5), "formate")
    c.arrow((0.75, 2.5), (1.66, 2.5), color="accent", width=1.6)
    c.text((0.42, 1.6), "serine")
    c.text((0.42, 1.1), "glycine")
    c.path([(0.68, 1.6), (1.0, 1.56), (1.16, 1.35), (1.0, 1.14), (0.72, 1.1)], width=1.2, arrow="->", smooth=True)
    c.arrow((1.16, 1.35), (1.66, 1.35), color="accent", width=1.6)
    # where it goes
    for y, words in ((2.5, "C2 and C8|of a purine"), (1.35, "the methyl group|of thymine"), (0.2, "methionine")):
        c.arrow((2.99, y), (3.42, y), color="accent", width=1.6)
        lines(c, (3.5, y), words, pos="right", align="left")
    c.arrow((3.85, 0.33), (3.85, 0.58), width=1.2)
    c.text((3.5, 0.7), "S-adenosylmethionine", pos="right")
