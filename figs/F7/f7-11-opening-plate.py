"""F7, Chapter 11, fig:f7-11-opening-plate. Five raw reads of yeast, rounds 106 to 135, and one letter N."""

from _f7_11 import BACK, CODE, PALE, fastq, inch, letter, say, tint  # noqa: F401
from bhb.figlib import figure

NAMES = ["12,931", "12,932", "12,933", "12,934", "12,935"]


@figure(
    "f7-11-opening-plate",
    size=(5.29, 3.5),
    alt=(
        "Five rows with thirty letters each, all of them A, C, G or T, with one exception: in the last row, read 12,935, "
        "the letter of round 123 is N. Below, seven letters of that row are drawn large, T, T, N, A, A, G, A. "
        "Under each stands a sign, the capital letter I under the six known letters and a hash sign under the N."
    ))
def opening_plate(c):
    inch(c)
    reads = fastq("short.fastq")[500:505]
    first, step, x0 = 106, 0.15, 0.72
    c.rounded_rect(-0.02, 1.62, x0 + 30 * step + 0.05, 3.42, 0.05, fill="white", color="muted", width=0.8, layer=BACK)
    say(c, x0 - 0.05, 3.27, "round 106", pos="right", gap=0, color="mutedtext")
    say(c, x0 + 30 * step - 0.02, 3.27, "round 135", pos="left", gap=0, color="mutedtext")
    for k, (_, seq, sig) in enumerate(reads):
        y = 2.95 - 0.28 * k
        say(c, 0.04, y, NAMES[k], pos="right", gap=0, color="mutedtext")
        for i in range(30):
            a = seq[first - 1 + i]
            x = x0 + step * (i + 0.5)
            if a == "N":
                c.rounded_rect(x - 0.085, y - 0.11, x + 0.085, y + 0.11, 0.02, fill=tint("accent", 0.8), color="accent", width=1.2)
                spot_x, spot_y = x, y
            letter(c, x, y, a)
    seq, sig = reads[4][1], reads[4][2]
    wide = 0.52
    left = 0.95
    c.segment((spot_x - 0.085, spot_y - 0.11), (left, 1.24), color="accent", width=0.8)
    c.segment((spot_x + 0.085, spot_y - 0.11), (left + 7 * wide, 1.24), color="accent", width=0.8)
    for i in range(7):
        k = 122 - 2 + i
        x = left + wide * (i + 0.5)
        n = seq[k] == "N"
        c.rounded_rect(x - 0.24, 0.62, x + 0.24, 1.2, 0.03, fill=tint("accent", 0.8) if n else PALE, color="accent" if n else "muted", width=1.4 if n else 0.8)
        c.text((x, 0.91), r"\texttt{" + seq[k] + "}", size="LARGE")
        c.text((x, 0.32), r"\texttt{" + ("\\#" if sig[k] == "#" else sig[k]) + "}", size="LARGE", color="accent" if n else "mutedtext")
    say(c, 0.04, 0.91, "letter", pos="right", gap=0)
    say(c, 0.04, 0.32, "doubt", pos="right", gap=0)
