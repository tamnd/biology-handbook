"""G2, Chapter 4, fig:g2-04-summary. The results of the chapter in four cards."""

from _g2_04 import BASE, CODE, DNA, HOT, PAPER, RNA, SHADE, beads, box, card, head, inch, lines, say, spot, tint  # noqa: F401
from bhb.figlib import figure

W, H, G = 2.56, 1.62, 0.14


@figure(
    "g2-04-summary",
    size=(5.3, 3.5),
    alt=(
        "Four cards. One change: GAG becomes GTG, glutamic acid becomes valine, and a spot moves to the right. One order: marks on "
        "a gene and on a chain joined by lines that do not cross. The gene fixes the order of the amino acids; amount, time, place, "
        "cutting and partners are fixed elsewhere. Some genes make RNA: a gene, an RNA and a ribosome."
    ))
def summary(c):
    inch(c)
    at = {}
    for i, words in enumerate(("One change", "One order", "The gene fixes the order", "Some genes make RNA")):
        x, y = (i % 2) * (W + G), -(i // 2) * (H + G)
        card(c, x, y, x + W, y + H)
        head(c, x + 0.12, y + H - 0.17, words, pos="right")
        at[i] = (x, y)
    x, y = at[0]
    for k, (codon, acid) in enumerate((("GAG", "Glu"), ("GTG", "Val"))):
        v = y + 0.98 - 0.62 * k
        for j, b in enumerate(codon):
            u = x + 0.14 + 0.165 * j
            hot = k == 1 and j == 1
            c.rounded_rect(u, v, u + 0.157, v + 0.22, 0.015, fill=BASE[b], color=HOT if hot else "ink", width=1.8 if hot else 0.6)
            c.text((u + 0.0785, v + 0.11), r"\smash{" + b + r"}\vphantom{H}", gap=0)
        c.arrow((x + 0.68, v + 0.11), (x + 0.84, v + 0.11), color="muted", width=1.1)
        c.circle((x + 1.06, v + 0.11), 0.19, fill=HOT if k else "#E4E7EC", color="ink", width=0.8)
        c.text((x + 1.06, v + 0.11), r"\smash{" + acid + r"}\vphantom{H}", gap=0, color="white" if k else "ink")
        c.arrow((x + 1.28, v + 0.11), (x + 1.44, v + 0.11), color="muted", width=1.1)
        a, b0 = x + 1.5, x + W - 0.12
        c.rounded_rect(a, v - 0.13, b0, v + 0.35, 0.02, fill=PAPER, color="muted", width=0.8)
        for dx, dy in ((0.12, 0.25), (0.16, -0.02), (0.78, 0.24), (0.8, 0.0), (0.45, 0.27)):
            spot(c, a + dx, v + dy, 0.055, 0.04)
        if k:
            c.circle((a + 0.35, v + 0.04), 0.055, color=HOT, width=0.9, dash="dashed")
            c.arrow((a + 0.41, v + 0.05), (a + 0.52, v + 0.08), color=HOT, width=0.9)
        spot(c, a + (0.6 if k else 0.35), v + (0.1 if k else 0.04), 0.06, 0.045, color=HOT, k=0)
    x, y = at[1]
    top, low = y + 1.08, y + 0.4
    box(c, x + 0.2, x + W - 0.2, top, 0.13, fill=DNA, color=DNA)
    box(c, x + 0.2, x + W - 0.2, low, 0.13, fill=SHADE)
    for a, b in ((0.35, 0.6), (0.7, 1.5), (1.05, 1.6), (1.4, 1.85), (1.75, 1.95), (2.1, 2.15)):
        c.segment((x + a, top + 0.06), (x + b, low - 0.06), color=HOT, width=1.3)
    say(c, x + 0.2, top + 0.17, "gene", pos="right")
    say(c, x + 0.2, low - 0.19, "chain", pos="right")
    x, y = at[2]
    beads(c, [(x + 0.4 + 0.22 * k, y + 1.1) for k in range(9)], r=0.075)
    say(c, x + 0.14, y + 0.76, "fixed elsewhere:", pos="right")
    say(c, x + 0.14, y + 0.5, "amount, time, place,", pos="right")
    say(c, x + 0.14, y + 0.26, "cutting, partners", pos="right")
    x, y = at[3]
    v = y + 0.72
    box(c, x + 0.14, x + 0.72, v, 0.2, fill=DNA, color=DNA)
    c.arrow((x + 0.79, v), (x + 0.99, v), color="muted", width=1.2)
    c.spline([(x + 1.06, v - 0.1), (x + 1.14, v + 0.15), (x + 1.24, v - 0.13), (x + 1.34, v + 0.15), (x + 1.44, v - 0.13), (x + 1.52, v + 0.1)], color=RNA, width=2.6)
    c.arrow((x + 1.6, v), (x + 1.8, v), color="muted", width=1.2)
    blob = tint(RNA, 0.6)
    c.spline([(x + 1.88, v - 0.02), (x + 2.0, v - 0.24), (x + 2.2, v - 0.27), (x + 2.38, v - 0.2), (x + 2.44, v - 0.02), (x + 2.16, v + 0.03)], closed=True, fill=blob, color=RNA, width=1.0)
    c.spline([(x + 1.86, v + 0.09), (x + 1.95, v + 0.33), (x + 2.16, v + 0.43), (x + 2.38, v + 0.33), (x + 2.46, v + 0.09), (x + 2.16, v + 0.05)], closed=True, fill=tint(RNA, 0.4), color=RNA, width=1.0)
    say(c, x + 0.43, y + 0.24, "gene")
    say(c, x + 1.29, y + 0.24, "RNA")
    say(c, x + 2.12, y + 0.24, "ribosome")
