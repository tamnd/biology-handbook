"""G2, Chapter 8, fig:g2-08-summary. The four results of the chapter in four cards."""

from _g2_08 import AMINO, CODE, POL, RNA, beads, card, head, inch, lines, ribosome, say, tile, tint, tipped, trna  # noqa: F401
from bhb.figlib import figure

W, H = 2.52, 1.6


@figure(
    "g2-08-summary",
    size=(5.35, 3.5),
    alt=(
        "Four cards. The code is kept by enzymes: a synthetase joins an amino acid to its tRNA, and the ribosome reads only "
        "the anticodon. The adaptor: an L with the amino acid at one tip and the anticodon at the other, 7 nanometres "
        "apart, first anticodon base loose. One round: bring, join, move, let go, 17 amino acids a second in a fast "
        "bacterium. The centre: RNA round the new peptide bond, no protein within 1.8 nanometres."
    ))
def summary(c):
    inch(c)
    at = []
    for k, words in enumerate(("enzymes keep the code", "one adaptor", "one round", "a centre of RNA")):
        x, y = (k % 2) * (W + 0.14), -(k // 2) * (H + 0.14)
        card(c, x, y, x + W, y + H)
        head(c, x + 0.12, y + H - 0.17, words, pos="right", gap=0)
        at.append((x, y))
    x, y = at[0]
    c.rounded_rect(x + 0.95, y + 0.3, x + 1.45, y + 1.1, 0.2, fill=tint(POL, 0.72), color=POL, width=1.0)
    lines(c, (x + 1.2, y + 0.14), "synthetase")
    c.circle((x + 0.3, y + 0.95), 0.075, fill=tint(AMINO, 0.35), color=AMINO, width=0.8)
    trna(c, x + 0.32, y + 0.24, 0.55, 1, 0.12, width=4.4)
    c.arrow((x + 0.55, y + 0.95), (x + 0.88, y + 0.85), color="muted", width=1.1)
    c.arrow((x + 0.58, y + 0.45), (x + 0.88, y + 0.52), color="muted", width=1.1)
    c.arrow((x + 1.52, y + 0.7), (x + 1.82, y + 0.7), color="muted", width=1.1)
    trna(c, x + 2.0, y + 0.42, 0.68, 1, 0.14, width=4.4, load=tint(AMINO, 0.35))
    x, y = at[1]
    q = trna(c, x + 0.85, y + 0.42, 0.88, 1, 0.42, width=7, load=tint(AMINO, 0.35))
    for k, b in enumerate("AAG"):
        tile(c, x + 0.85 + 0.18 * (k - 1), y + 0.26, b)
    c.path([(x + 0.95, y + 0.42), q - (0.0, 0.1)], color="ink", width=0.8, dash="dashed")
    say(c, x + 1.27, y + 0.62, "7 nm", pos="right", gap=0)
    say(c, q[0] + 0.12, q[1], "amino acid", pos="right", gap=0)
    say(c, x + 1.2, y + 0.26, "anticodon", pos="right", gap=0)
    x, y = at[2]
    tipped(c, [(x + 0.15, y + 0.4), (x + 1.4, y + 0.4)], width=2.4)
    ribosome(c, x + 0.7, y + 0.42, 1.0)
    trna(c, x + 0.62, y + 0.45, 0.4, 1, 0.04, width=2.6)
    trna(c, x + 0.88, y + 0.45, 0.4, -1, 0.04, width=2.6)
    beads(c, [(x + 0.75, y + 0.88), (x + 0.73, y + 0.98), (x + 0.65, y + 1.05), (x + 0.68, y + 1.15), (x + 0.6, y + 1.22)])
    for k, words in enumerate(("bring", "join", "move", "let go")):
        say(c, x + 1.6, y + 1.18 - 0.2 * k, f"{k + 1}~{words}", pos="right", gap=0)
    say(c, x + 1.36, y + 0.16, "17 in a second", pos="right", gap=0)
    x, y = at[3]
    u, v = x + 0.72, y + 0.72
    c.circle((u, v), 0.56, fill=tint(RNA, 0.5), color=RNA, width=1.0)
    for a, b in ((-0.52, 0.3), (0.5, 0.36), (0.56, -0.24), (-0.5, -0.36)):
        c.spline([(u + a - 0.08, v + b - 0.06), (u + a, v + b + 0.07), (u + a + 0.03, v + b - 0.06), (u + a + 0.1, v + b + 0.05)], color=POL, width=1.8)
    c.circle((u, v), 0.2, fill="white", color="ink", width=0.8)
    c.path([(u - 0.09, v), (u + 0.09, v)], color=AMINO, width=1.2)
    for s in (-0.09, 0.09):
        c.circle((u + s, v), 0.045, n=20, fill=tint(AMINO, 0.35), color=AMINO, width=0.6)
    lines(c, (x + 1.94, y + 0.74), "no protein|within|1.8 nm")
