"""M2, Chapter 16, fig:m2-16-guthrie-plate. Bacteria that grow only where a disc brings much phenylalanine."""

from _m2_16 import growth, inch, lines
from bhb.figlib import figure

STEP = 0.46
KNOWN = [0.0, 0.07, 0.1, 0.13, 0.165, 0.2]  # the halos of the discs with a known amount, drawn and not measured


@figure(
    "m2-16-guthrie-plate",
    size=(5.35, 2.95),
    alt=(
        "A flat tray of agar with five rows of six dark discs. The middle row has discs with a known amount of phenylalanine that"
        " rises from left to right, and the pale halos of bacteria round them grow from none to wide. Of the 24 discs of babies in"
        " the other four rows, 23 have no halo and one has a wide halo."
    ))
def tray(c):
    inch(c)
    w, h = 6 * STEP + 0.2, 5 * STEP + 0.2
    c.rounded_rect(-0.05, -0.05, w + 0.05, h + 0.05, 0.1, fill="white", color="ink", width=1.2)
    c.rounded_rect(0, 0, w, h, 0.07, fill="#EFE8D2", color="#B9AE8A", width=0.7)
    for row in range(5):
        for k in range(6):
            x, y = 0.1 + STEP * (k + 0.5), 0.1 + STEP * (4.5 - row)
            r = KNOWN[k] if row == 2 else 0.175 if (row, k) == (3, 1) else 0
            growth(c, x, y, r, spot="#2F353D" if row == 2 else "#8E2A1E")
    y = 0.1 + STEP * 2.5
    c.segment((w + 0.1, y), (w + 0.32, y), color="muted", width=0.9)
    lines(c, (w + 1.15, y), "known amounts,|rising to the right")
    y = 0.1 + STEP * 4
    c.segment((w + 0.1, y), (w + 0.32, y), color="muted", width=0.9)
    lines(c, (w + 1.15, y), "one disc|for each baby")
    y = 0.1 + STEP * 1.5
    c.path([(w + 0.32, y - 0.32), (w + 0.1, y - 0.32), (0.1 + STEP * 1.5 + 0.2, y - 0.08)], color="accent", width=1.0)
    lines(c, (w + 1.15, y - 0.32), "a wide halo:|test this baby again", color="accent")
