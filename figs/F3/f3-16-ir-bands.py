"""F3, Chapter 16, fig:f3-16-ir-bands. The infrared bands of the common groups on the scale of wavenumber."""

from _f3_16 import WAVE, axis, scale
from _f3_kit import CODE, f, inch, lines  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-16-ir-bands",
    size=(5.02, 2.2),
    alt="A horizontal scale of wavenumber running from 4000 on the left down to 500 on the right, the usual"
    " direction of an infrared chart. Coloured bands stand on it: a broad band marked O-H and N-H near"
    " 3300, a band marked C-H near 2900, a narrow tall band marked C=O, strong, near 1715, a low band"
    " marked C=C, weak, near 1650, and a band marked C-O near 1100. The region below 1500 is shaded and"
    " labelled the fingerprint region. A caption reads read the groups from the left; below 1500 the"
    " pattern belongs to one molecule.")
def ir_bands(c):
    inch(c)
    at = scale(0.1, 4.75, 4000, 500)
    axis(c, 0, 4.85, 0, at, (4000, 3500, 3000, 2500, 2000, 1500, 1000, 500))
    c.label((1.75, -0.32), WAVE, pos="below", gap=0)
    high = 0.85
    c.path(
        [(at(1500), 0), (at(500), 0), (at(500), high), (at(1500), high)],
        closed=True,
        fill=tint("ink", 0.9),
        color=None,
        layer=BACK,
    )
    c.polyline(
        [(at(1500) + 0.02, -0.28), (at(1500) + 0.02, -0.33), (at(500), -0.33), (at(500), -0.28)],
        color="muted",
        width=0.8,
    )
    c.text((at(1000), -0.37), "fingerprint region", pos="below", gap=0, color="muted")
    for a, b, h, color in (
        (3550, 3150, 0.7, "water"),
        (3000, 2850, 0.6, "membrane"),
        (1745, 1690, 0.85, "accent"),
        (1665, 1635, 0.3, "plastid"),
        (1200, 1050, 0.6, "dna"),
    ):
        c.path([(at(a), 0), (at(b), 0), (at(b), h), (at(a), h)], closed=True, fill=tint(color, 0.35), color=None)
    lines(c, (at(3350), 0.76), "O-H and N-H:|broad", pos="above", gap=0)
    c.label((at(2925), 0.66), f("C-H"), pos="above", gap=0)
    c.label((at(1745) - 0.05, 0.75), f("C=O"), pos="left", gap=0, color="accent")
    c.text((at(1745) - 0.05, 0.56), "strong", pos="left", gap=0, color="accent")
    c.segment((at(1650), 0.32), (at(1600), 0.95), color="muted", width=0.7)
    c.label((at(1600), 1.14), f("C=C"), pos="above", gap=0)
    c.text((at(1600), 0.98), "weak", pos="above", gap=0)
    c.label((at(1125), 0.62), f("C-O"), pos="above", gap=0)
    c.text(
        (2.43, -0.68),
        "read the groups from the left; below 1500 the pattern belongs to one molecule",
        pos="center",
        color="muted",
    )
