"""G2, Chapter 7, fig:g2-07-sentence-strip. A sentence of words of three letters, with letters lost and added."""

from _g2_07 import CODE, RED, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint

STEP = 0.152
GAP = 0.09
BLUE, GREY = tint("series1", 0.72), tint("muted", 0.62)
# a row: its name, its words, and the words that are spoiled
ROWS = (
    ("as written", "THE FAT CAT ATE THE BIG RAT", ()),
    ("one letter lost", "THE ATC ATA TET HEB IGR AT", (1, 2, 3, 4, 5, 6)),
    ("one lost,|one added", "THE ATC AXT ATE THE BIG RAT", (1, 2)),
    ("three added", "THE FXA TCA XTA TEX THE BIG RAT", (1, 2, 3, 4)),
)


def word(c, x, y, letters, grey):
    """Boxes side by side, with one label over all of them, so that a sidecar can give another word."""
    for k, one in enumerate(letters):
        c.rounded_rect(x + k * STEP, y - 0.12, x + (k + 1) * STEP - 0.008, y + 0.12, 0.015,
                       fill=RED if one == "X" else GREY if grey else BLUE, color="ink", width=0.7)
    c.text((x + len(letters) * STEP / 2 - 0.004, y),
           r"\smash{" + "".join(r"\makebox[11pt]{" + one + "}" for one in letters) + r"}\vphantom{H}", box=(len(letters) * 0.38, 0.4))


@figure(
    "g2-07-sentence-strip",
    size=(5.29, 2.05),
    alt=(
        "Four rows of letters in boxes, in groups of three. Row 1, as written: THE FAT CAT ATE THE BIG RAT. Row 2, one "
        "letter lost: THE ATC ATA TET HEB IGR AT, with all groups after the first in grey. Row 3, one lost and one added: "
        "THE ATC AXT ATE THE BIG RAT, with two groups in grey and a red X. Row 4, three added: THE FXA TCA XTA TEX THE BIG "
        "RAT, with four groups in grey and three red letters X."
    ))
def sentence_strip(c):
    inch(c)
    for k, (name, row, grey) in enumerate(ROWS):
        y = -k * 0.52
        lines(c, (0.0, y), name, pos="right", align="left", gap=0)
        for i, letters in enumerate(row.split()):
            word(c, 0.98 + i * (3 * STEP + GAP), y, letters, i in grey)
