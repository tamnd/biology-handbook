"""G2, Chapter 5, fig:g2-05-two-strands. The first bases of the message of lpp of Escherichia coli on their template."""

from _g2_05 import CODE, DNA1, DNA2, FIVE, PAIR, RNA, THREE, inch, letters, lpp, say  # noqa: F401
from bhb.figlib import figure

STEP = 0.215


@figure(
    "g2-05-two-strands",
    size=(5.29, 2.6),
    alt=(
        "Three rows of lettered boxes. The top row is the coding strand, from 5' at the left to 3' at the right: AAC GCTACATGGAGATTAA. The bottom row is the template strand, from 3' "
        "to 5': TTG CGATGTACCTCTAATT. On the template lies the RNA from 5' to 3': GCUACAUGGAG, eleven letters that pair with those below. A loose letter A stands at the right end of the RNA with an arrow "
        "to its place over a T of the template."
    ))
def two_strands(c):
    inch(c)
    s = lpp()[47:67]
    top, low, mid = 1.75, 0.0, 0.41
    x1 = (len(s) - 1) * STEP
    letters(c, 0, top, s, STEP, r=0.095, up=False)
    letters(c, 0, low, "".join(PAIR[b] for b in s), STEP, r=0.095)
    for y, col, a, b in ((top + 0.02, DNA1, FIVE, THREE), (low - 0.02, DNA2, THREE, FIVE)):
        c.path([(-0.13, y), (x1 + 0.13, y)], color=col, width=2.6)
        c.text((-0.14, y - 0.02 if y > 1 else y + 0.02), a, pos="left", gap=2.5)
        c.text((x1 + 0.14, y - 0.02 if y > 1 else y + 0.02), b, pos="right", gap=2.5)
    rna = s[3:14].replace("T", "U")
    letters(c, 3 * STEP, mid, rna, STEP, r=0.095, up=False)
    c.path([(3 * STEP - 0.13, mid + 0.02), (13 * STEP + 0.1, mid + 0.02)], color=RNA, width=2.6)
    c.text((3 * STEP - 0.14, mid), FIVE, pos="left", gap=2.5)
    x = 14 * STEP
    letters(c, x + 0.5, mid + 0.52, "A", STEP, r=0.095, up=False)
    c.arrow((x + 0.4, mid + 0.3), (x + 0.06, mid - 0.06), width=1.1)
    c.text((x + 0.62, mid + 0.42), "the next letter", pos="right", gap=2)
    say(c, 0, top + 0.2, "coding strand", pos="right", gap=0)
    say(c, 0, low - 0.2, "template strand", pos="right", gap=0)
    say(c, 3 * STEP, mid + 0.2, "RNA", pos="right", gap=0)
    c.path([(3 * STEP, top - 0.25), (3 * STEP, top - 0.42)], width=0.8)
    say(c, 3 * STEP + 0.04, top - 0.42, "place 1", pos="right", gap=0)
