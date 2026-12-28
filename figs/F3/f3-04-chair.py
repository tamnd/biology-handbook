"""F3, Chapter 4, fig:f3-04-chair. The two chairs of cyclohexane; the flip swaps axial and equatorial bonds."""

from _f3_kit import CODE, Part, both, chair, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-chair",
    size=(5.29, 2.3),
    alt="Two drawings of the cyclohexane chair side by side, joined by a double-headed arrow labelled ring"
    " flip. In each, six carbon atoms form a folded ring that looks like a deckchair, with one corner"
    " raised and the opposite corner dropped. From each carbon two bonds point off the ring. The axial"
    " bonds point straight up or straight down, drawn in the accent colour, and alternate up, down, up,"
    " down around the ring. The equatorial bonds point outward around the rim, drawn in grey. A note says"
    " in the flip every axial bond becomes equatorial and every equatorial bond becomes axial.")
def draw_chair(c):
    inch(c)
    for x, up in ((1.15, False), (4.05, True)):
        ring, axial, equatorial = chair(12 if up else -12, up=up)
        p = Part(c, (x, 0), 0.52)
        for r, a, e in zip(ring, axial, equatorial, strict=True):
            p.segment(r, r + 0.72 * a, color="accent", width=1.6)
            p.segment(r, r + 0.72 * e, color="muted", width=1.6)
        p.polygon(ring, color="ink", width=1.4)
    c.arrow((2.25, 0), (2.95, 0), width=1.0, both=True)
    c.text((2.6, 0.05), "ring flip", pos="above")
    c.text((1.0, 0.78), "axial, up or down", pos="center", color="accent")
    c.text((4.2, 0.78), "equatorial, round the rim", pos="center", color="muted")
    lines(
        c,
        (2.6, -0.78),
        "in the flip every axial bond becomes equatorial,|and every equatorial bond becomes axial",
        pos="below",
        gap=0,
    )
