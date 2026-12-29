"""F6, Chapter 8, fig:f6-08-open-frames (05-open-frames-in-a-virus.md). The 67 open frames of phage lambda on a map."""

from _f6_08 import DARK, genes, genome, head, lead, open_frames, other, rect, say, w
from bhb.figlib import figure

W, H = w(1), 3.20
LEFT, RIGHT = 0.80, W - 0.14
N = 48502
YS = [2.44, 2.18, 1.92, 1.40, 1.14, 0.88]


def across(letter):
    return LEFT + (RIGHT - LEFT) * letter / 50000


@figure("f6-08-open-frames", size=(W, H), aspect="equal",
        alt="Six horizontal lines, one for each reading, over a scale from letter 1 to letter 48,502. The upper three lines are the frames of the strand of the file, and the lower three are the frames of the other strand. Boxes on the "
            "lines are the 67 open frames with 100 codons or more. The 46 boxes that end at the stop of a gene are dark, and the 21 others are white. The longest dark box, marked J, runs from letter 15,505 to 18,903 in frame one. A long "
            "white box lies under it on the other strand, with the mark 564.")
def frames(c):
    c.view(0, W, 0, H)
    ends = {("+", last) for s, _, last, _ in genes() if s == "+"} | {("-", first) for s, first, _, _ in genes() if s == "-"}
    dark = white = 0
    marks = {}
    for k in range(6):
        strand = "+" if k < 3 else "-"
        text = genome() if k < 3 else other(genome())
        y = YS[k]
        c.segment((across(1), y), (across(N), y), color="muted", width=0.8)
        say(c, across(1) - 0.10, y, str(k % 3 + 1), pos="left")
        for start, codons in open_frames(text, k % 3, 100):
            a, b = start + 1, start + 3 * codons + 3
            if strand == "-":
                a, b = N + 1 - b, N + 1 - a
            hit = (strand, b if strand == "+" else a) in ends
            dark, white = dark + hit, white + (not hit)
            rect(c, across(a), y - 0.075, across(b), y + 0.075, fill=DARK if hit else "white", color="ink", width=0.8)
            marks[codons] = (across(a), across(b), y, k)
    assert (dark, white) == (46, 21)
    head(c, 0.04, YS[0] + 0.30, "strand of the file, 5' to 3' from left to right", pos="right")
    head(c, 0.04, YS[3] + 0.26, "other strand, 5' to 3' from right to left", pos="right")
    say(c, 0.04, YS[1], "frame", pos="right")
    say(c, 0.04, YS[4], "frame", pos="right")
    a, b, y, k = marks[1132]
    assert k == 0
    c.text(((a + b) / 2, y), r"\strut\textbf{J}", color="white")
    a, b, y, k = marks[564]
    lead(c, ((a + b) / 2, y), ((a + b) / 2 + 0.04, 0.70))
    say(c, (a + b) / 2 + 0.04, 0.62, "564 codons")
    c.segment((LEFT, 0.42), (RIGHT, 0.42), width=0.8)
    for v in range(0, 50001, 10000):
        c.segment((across(v), 0.42), (across(v), 0.37), width=0.8)
        say(c, across(v), 0.26, f"{v:,}" if v else "0")
    y = H - 0.13
    rect(c, 0.80, y - 0.06, 1.02, y + 0.06, fill=DARK, color="ink", width=0.8)
    say(c, 1.08, y, "ends where a gene ends", pos="right")
    rect(c, 2.94, y - 0.06, 3.16, y + 0.06, fill="white", color="ink", width=0.8)
    say(c, 3.22, y, "does not", pos="right")
