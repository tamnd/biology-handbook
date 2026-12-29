"""G2, Chapter 12, fig:g2-12-three-injections. The test of 1998: one strand, the other strand, both."""

from _g2_12 import FIVE, RNA, THREE, duplex, head, inch, say, worm
from bhb.figlib import figure, tint

LOW = tint("rna", 0.4)


@figure(
    "g2-12-three-injections",
    size=(5.29, 3.45),
    alt=(
        "Three rows with an arrow in each from what was injected to the offspring. Row 1: one orange strand of RNA from 5' to 3', the sense strand; "
        "the young worms move smoothly. Row 2: a paler strand from 3' to 5', the antisense strand; the young worms move smoothly. "
        "Row 3: both strands, paired; the young worms are drawn with jagged marks around them, because they twitch."
    ))
def three_injections(c):
    inch(c)
    head(c, 0.0, 3.3, "injected into the mother", pos="right", gap=0)
    head(c, 3.05, 3.3, "her offspring", pos="right", gap=0)
    for k, (words, fate) in enumerate((("sense strand", "move as usual"), ("antisense strand", "move as usual"), ("both strands", "twitch"))):
        y = 2.72 - 1.08 * k
        say(c, 0.25, y + 0.27, words, pos="right", gap=0)
        if k == 0:
            c.segment((0.25, y), (1.95, y), color=RNA, width=2.4)
            c.text((0.25, y), FIVE, pos="left", gap=2.5), c.text((1.95, y), THREE, pos="right", gap=2.5)
        elif k == 1:
            c.segment((0.25, y), (1.95, y), color=LOW, width=2.4)
            c.text((0.25, y), THREE, pos="left", gap=2.5), c.text((1.95, y), FIVE, pos="right", gap=2.5)
        else:
            duplex(c, 0.25, 1.95, y, gap=0.2, width=2.4, low=LOW)
            for d, a, b in ((0.1, FIVE, THREE), (-0.1, THREE, FIVE)):
                c.text((0.25, y + d), a, pos="left", gap=2.5), c.text((1.95, y + d), b, pos="right", gap=2.5)
        c.arrow((2.35, y), (2.85, y), width=1.3)
        for i in range(3):
            x, v = 3.45 + 0.68 * i, y + (0.1 if i % 2 else -0.06)
            if k < 2:
                worm(c, x, v, 0.6, 0.085, waves=1.25, amp=0.1, phase=1.3 * i)
            else:
                worm(c, x, v, 0.56, 0.085, waves=0.5, amp=0.02, phase=1.3 * i)
                for dx in (-0.16, 0.02, 0.2):
                    for s in (1, -1):
                        c.path([(x + dx - 0.05, v + s * 0.09), (x + dx - 0.015, v + s * 0.15), (x + dx + 0.015, v + s * 0.09), (x + dx + 0.05, v + s * 0.15)], color="ink", width=0.8)
        say(c, 4.12, y - 0.34, fate)
