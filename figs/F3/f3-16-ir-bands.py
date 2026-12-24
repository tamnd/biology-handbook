"""F3, Chapter 16, fig:ir-bands. Where the common groups absorb on the infrared wavenumber scale."""

from _f3_16 import CODE, w, wn_pos  # noqa: F401
from bhb.figlib import figure

ALT = ("A horizontal scale of wavenumber running from 4000 on the left down to 500 on the right, the usual direction"
       " of an infrared chart. Labelled bands sit along it: a broad band marked O-H and N-H near 3300, a band marked"
       " C-H near 2900, a strong narrow band marked C=O near 1715, a weak band marked C=C near 1650, and a band"
       " marked C-O near 1100. The region below 1500 is shaded and labelled the fingerprint region. A caption reads"
       " read the groups from the left; below 1500 the pattern is unique to the molecule.")

TICKS = [4000, 3000, 2000, 1000, 500]
BANDS = [
    (3300, 1.4, r"\mathrm{O{-}H},\ \mathrm{N{-}H}", "broad"),
    (2900, 1.0, r"\mathrm{C{-}H}", None),
    (1715, 1.7, r"\mathrm{C{=}O}", "strong"),
    (1650, 0.7, r"\mathrm{C{=}C}", "weak"),
    (1100, 1.1, r"\mathrm{C{-}O}", None),
]


@figure("f3-16-ir-bands", size=(w(0.95), 3.0), aspect="auto", alt=ALT)
def ir_bands(c):
    y = 0.5
    # the shaded fingerprint region, below 1500 wavenumbers
    xf = wn_pos(1500)
    c.region([(xf, y), (3.5, y), (3.5, y + 2.6), (xf, y + 2.6)], color="light", k=0.5)
    c.text(((xf + 3.5) / 2, y + 0.25), "fingerprint region", pos="center", size="scriptsize", color="mutedtext")
    # the scale, drawn left (4000) to right (500)
    c.path([(0, y), (3.6, y)], color="ink", width=0.6, arrow="->")
    c.label((3.6, y), r"\text{wavenumber}/\mathrm{cm^{-1}}", pos="below", size="footnotesize", gap=3)
    for wn in TICKS:
        x = wn_pos(wn)
        c.segment((x, y), (x, y - 0.08), color="ink", width=0.5)
        c.text((x, y - 0.08), str(wn), pos="below", size="footnotesize", color="ink")
    # the bands, as narrow or broad markers rising from the scale
    for wn, h, lab, note in BANDS:
        x = wn_pos(wn)
        if note == "broad":
            c.spline([(x - 0.22, y + h - 0.35), (x, y + h), (x + 0.22, y + h - 0.35)],
                     color="accent", width=1.3)
        else:
            c.segment((x, y), (x, y + h), color="accent", width=1.4)
        c.label((x, y + h), lab, pos="above", size="scriptsize", color="ink")
        if note and note != "broad":
            c.text((x, y + h - 0.3), note, pos="right", size="scriptsize", color="mutedtext")
    c.text((1.8, y + 2.85), "read the groups from the left; below 1500 the pattern is unique to the molecule",
           pos="center", size="scriptsize", color="ink")
