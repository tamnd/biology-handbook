"""F11, Chapter 12, fig:summary. The chapter on one page: why, the ban, and who keeps it."""

from _f11_12 import CODE, box, mid, stone, tint, w, words  # noqa: F401
from bhb.figlib import figure

WHY = [("hits", "everybody"), ("turns healing", "round"), ("comes", "back")]
LINES = ["1  never", "2  destroy", "3  do not help", "4  make it law"]
KEEP = ["states write reports", "professions set codes", "people speak", "courts name the wrong", "an office in Geneva helps"]


@figure("f11-12-summary", size=(w(1), 2.95), aspect="equal",
        alt="A flow from left to right in three parts. Left, why it is wrong, three grey stones: hits "
            "everybody, turns healing round, comes back. Middle, the ban, a page with four lines: 1 never, "
            "2 destroy, 3 do not help, 4 make it law. Below the page the words: the test is, what for? "
            "Right, who keeps it, five boxes: states write reports, professions set codes, people speak, "
            "courts name the wrong, an office in Geneva helps. A dashed box at the bottom reads: missing, a "
            "right to look.")
def summary(c):
    mid(c, 0.62, 2.8, "why it is wrong")
    mid(c, 2.3, 2.8, "the ban")
    mid(c, 4.32, 2.8, "who keeps it")
    for k, lines in enumerate(WHY):
        y = 2.08 - 0.62 * k
        stone(c, 0.02, y, 1.22, y + 0.52, "fact")
        mid(c, 0.62, y + 0.26, lines)
    c.segment((1.27, 1.72), (1.56, 1.72), color="ink", width=1.6, arrow="->")
    box(c, 1.62, 1.1, 2.98, 2.6, fill="white", width=1.4)
    for k, line in enumerate(LINES):
        words(c, 1.7, 2.38 - 0.35 * k, line)
    mid(c, 2.3, 0.72, ("the test is:", "what for?"))
    c.segment((3.03, 1.72), (3.29, 1.72), color="ink", width=1.6, arrow="->")
    for k, line in enumerate(KEEP):
        y = 2.31 - 0.32 * k
        c.rounded_rect(3.35, y, 5.28, y + 0.27, 0.06, color="ink", width=1.0, fill=tint("series5", 0.85))
        mid(c, 4.315, y + 0.135, line)
    c.rounded_rect(3.35, 0.52, 5.28, 0.88, 0.06, color="ink", width=1.2, dash="dashed", fill="white")
    mid(c, 4.315, 0.7, "missing: a right to look")
