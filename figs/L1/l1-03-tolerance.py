"""L1, Chapter 3, fig:l1-03-tolerance (01-rice-and-the-salt-tide.md). Three bands of one range of tolerance. A drawing with no numbers."""

from _l1_03 import CODE, LEAF, hill, rect, say, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(0.92), 3.1
MID = 2.43
BANDS = [("breeds", 0.62, 0.92, 0.38), ("grows", 1.15, 0.60, 0.58), ("stays alive", 1.72, 0.28, 0.76)]


@figure("l1-03-tolerance", size=(W, H), aspect="equal",
        alt="A curve shaped like a hill over an axis that runs from little to much of a condition. Under the curve lie three horizontal bars, one below the other. The shortest says breeds, the longer "
            "one says grows, and the longest says stays alive. All three are centred under the top of the hill. To the left and the right of the longest bar stands the word dies.")
def tolerance(c):
    c.view(0, W, 0, H)
    base = 1.62
    c.path([(0.2, base), (W - 0.12, base)], color="ink", width=1.0, arrow="->")
    c.path(hill(MID - 1.72, MID + 1.72, base, 1.15), color="accent", width=1.7)
    c.text((0.2, base), "\\strut little", pos="below right", gap=1, color="mutedtext")
    c.text((W - 0.12, base), "\\strut much", pos="below left", gap=1, color="mutedtext")
    say(c, MID, 2.93, "how well the organism does", color="mutedtext")
    for name, half, y, k in BANDS:
        for s in (-1, 1):
            c.segment((MID + s * half, y + 0.24), (MID + s * half, base), color="muted", width=0.6, dash="dashed")
        rect(c, MID - half, y, MID + half, y + 0.24, fill=tint("plastid", k + 0.12), color="ink", width=0.7)
        say(c, MID, y + 0.12, name)
    say(c, 0.35, 0.40, "dies")
    say(c, W - 0.35, 0.40, "dies")
