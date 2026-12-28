"""E1, Chapter 3, fig:e1-03-chromosome-two. Human chromosome 2 and the chimpanzee chromosomes 2A and 2B at one scale.

Lengths and positions in millions of bases (Mb), read from the assemblies in the UCSC browser (perez2025): human hs1 (nurk2022),
chimpanzee as in yoo2025. The chimpanzee chromosomes are placed so that the matching centromeres stand under one another; 2A
is turned round. The place of the old centromere: hillier2005.
"""

from _e1_03 import w
from bhb.figlib import figure, tint

LEN = 242.7
CEN, OLD, JOINT = 93.5, 132.6, 114.03
A_LEN, A_CEN = 122.85, 30.15       # 2A: the middle of the centromere from the tip of the short arm
B_LEN, B_CEN = 144.48, 33.7


def chrom(c, x0, x1, y, h, waist, color, faint=False):
    """A bar with round ends in data units; waist: the place of the centromere, or None."""
    r = 2.6
    fill = tint(color, 0.55)
    top = [(x0, y - 0.5 * h), (x0, y + 0.5 * h), (x0 + r, y + h)]
    if waist is not None:
        top += [(waist - 4.5, y + h), (waist - 0.8, y + 0.42 * h), (waist + 0.8, y + 0.42 * h), (waist + 4.5, y + h)]
    top += [(x1 - r, y + h), (x1, y + 0.5 * h), (x1, y - 0.5 * h), (x1 - r, y - h)]
    if waist is not None:
        top += [(waist + 4.5, y - h), (waist + 0.8, y - 0.42 * h), (waist - 0.8, y - 0.42 * h), (waist - 4.5, y - h)]
    top += [(x0 + r, y - h)]
    c.polygon(top, fill=fill, color=color, width=0.9)


@figure("e1-03-chromosome-two", size=(w(1), 3.1), aspect="auto",
        alt="Three bars at one scale over an axis from 0 to 250 million bases. The top bar is human chromosome 2, 243 long, with "
            "a waist at 94 for its working centromere, a mark at 114 for the joint and a mark at 133 for the old "
            "centromere. Below it lies chimpanzee chromosome 2A, turned round, whose centromere stands at 94 under that "
            "of the human, and lower chimpanzee chromosome 2B, whose centromere stands at 133 under the old human one. "
            "Dashed lines join the matching centromeres. The short arms of 2A and 2B overlap near 114.")
def chromosome_two(c):
    c.view(-4, 256, -0.75, 4.2)
    c.arrow((-2, 0), (255, 0), color="ink", width=0.9)
    for t in (0, 50, 100, 150, 200, 250):
        c.tick((t, 0), (0, 1), 3.5)
        c.text((t, -0.07), str(t), pos="below")
    c.text((125, -0.58), "place along the chromosome, millions of bases", pos="center")
    a_tip = CEN + A_CEN           # the tip of the short arm of 2A, on the right after the turn
    a0 = a_tip - A_LEN
    b0 = OLD - B_CEN
    b1 = b0 + B_LEN
    h = 0.24
    for x, y1 in ((CEN, 1.95 + h), (OLD, 0.75 + h)):
        c.segment((x, y1), (x, 3.1 - h * 1.05), color="muted", width=0.9, dash="dashed")
    chrom(c, 0.0, LEN, 3.1, h, CEN, "series1")
    # the part that matches 2B in its colour
    c.polygon([(JOINT, 3.1 - h), (LEN - 2.6, 3.1 - h), (LEN, 3.1 - 0.5 * h), (LEN, 3.1 + 0.5 * h), (LEN - 2.6, 3.1 + h),
               (JOINT, 3.1 + h)], fill=tint("series5", 0.6), color="series5", width=0.9)
    c.polygon([(OLD - 1.4, 3.1 - h), (OLD + 1.4, 3.1 - h), (OLD + 1.4, 3.1 + h), (OLD - 1.4, 3.1 + h)],
              fill="white", color="series5", width=0.9)
    c.segment((JOINT, 3.1 - h * 1.25), (JOINT, 3.1 + h * 1.25), color="ink", width=1.6)
    chrom(c, a0, a_tip, 1.95, h, CEN, "series1")
    chrom(c, b0, b1, 0.75, h, OLD, "series5")
    c.text((2, 3.98), r"\textbf{human 2}", pos="right")
    c.text((2, 2.44), r"\textbf{chimpanzee 2A}", pos="right")
    c.text((172, 1.22), r"\textbf{chimpanzee 2B}", pos="right")
    c.text((74, 3.62), "centromere", pos="center")
    c.text((114, 3.98), "joint", pos="center")
    c.segment((JOINT, 3.1 + h * 1.3), (114, 3.82), color="ink", width=0.7)
    c.segment((CEN - 1, 3.1 + 0.14), (84, 3.48), color="ink", width=0.7)
    c.segment((OLD + 0.5, 3.1 + h), (142, 3.48), color="ink", width=0.7)
    c.text((134, 3.62), "old centromere", pos="right")
