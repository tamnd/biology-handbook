"""F7, Chapter 16, fig:f7-16-melk-blot. The blot of the MELK paper, redrawn: the band is there in the control and gone where the gene was cut.

Redrawn from Giuliano and co-workers 2018 (eLife 7:e32838), figure 2 supplement 1B, under CC BY 4.0."""

from _f7_16 import CODE, PALE, band, head, inch, say  # noqa: F401
from bhb.figlib import BACK, figure

# (label, strength in the control lane, strength in the cut lane)
ROWS = [
    ("MELK (antibody 1)", 0.9, 0.0),
    ("MELK (antibody 2)", 0.8, 0.0),
    ("loading control", 0.75, 0.78),
]


@figure(
    "f7-16-melk-blot",
    size=(5.3, 3.15),
    alt=(
        "A redrawn blot with two pairs of lanes, one pair for each of two cell lines. In each pair the left lane is "
        "a control clone and the right lane is a clone with the MELK gene cut. Two antibodies against MELK each give "
        "a band in the control lane and no band in the cut lane. A loading control band is equal in both lanes. The "
        "drawing is redrawn from Giuliano and co-workers 2018 under the Creative Commons Attribution licence."
    ))
def melk_blot(c):
    inch(c)
    pairs = [("cell line A", 1.25), ("cell line B", 3.2)]
    lw = 0.55
    for name, px in pairs:
        head(c, px + lw / 2, 3.0, name)
        say(c, px, 2.68, "control")
        say(c, px + lw, 2.68, "gene cut")
        c.rounded_rect(px - 0.32, 0.55, px + lw + 0.32, 2.5, 0.03, fill="#F7F7F4", color="muted", width=0.8, layer=BACK)
        for i, (lab, sc, sk) in enumerate(ROWS):
            y = 2.25 - i * 0.62
            band(c, px, y, sc, color="muted" if i == 2 else "series1")
            band(c, px + lw, y, sk, color="muted" if i == 2 else "series1")
            if px == pairs[0][1]:
                say(c, 0.78, y, lab, pos="left")
    say(c, 2.3, 0.3, "A band in the control lane, gone where the gene was cut: two antibodies agree.", pos="below")
    say(c, 2.3, 0.02, r"\textit{Redrawn from Giuliano and co-workers 2018, eLife, CC BY 4.0.}", pos="below", size="footnotesize")
