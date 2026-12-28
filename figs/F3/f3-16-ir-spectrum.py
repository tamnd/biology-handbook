"""F3, Chapter 16, fig:f3-16-ir-spectrum. The infrared spectra of an alcohol and of a ketone, one above the other."""

from _f3_16 import WAVE, axis, light, ring, scale
from _f3_kit import CODE, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-16-ir-spectrum", size=(5.02, 3.5),
        alt="Two infrared spectra one above the other, each a trace of transmittance that dips downward, on a"
            " wavenumber axis from 4000 on the left to 500 on the right. The top trace, labelled an alcohol, has a"
            " broad deep dip near 3300 ringed and labelled broad O-H, a dip near 2900 for C-H, and a dip near 1050"
            " for C-O, with no dip near 1715. The bottom trace, labelled a ketone, has a sharp deep dip near 1715"
            " ringed and labelled C=O, a dip near 2900 for C-H, and no broad dip near 3300. A caption reads the"
            " alcohol shows a broad O-H and no carbonyl; the ketone shows a sharp carbonyl and no O-H.")
def ir_spectrum(c):
    inch(c)
    at = scale(0.1, 4.75, 4000, 500)
    top, low = 0.72, -0.78
    for y, title in ((top, "an alcohol"), (low, "a ketone")):
        c.text((0.0, y + 0.98), title, pos="right", gap=0)
        c.segment((0, y - 0.2), (4.85, y - 0.2), color="muted", width=0.5)
    light(c, at, top, 0.8, ((3320, 0.82, 170), (2930, 0.62, 45), (1450, 0.25, 30), (1375, 0.2, 25), (1050, 0.8, 40), (880, 0.2, 22)))
    light(c, at, low, 0.8, ((2960, 0.5, 50), (1715, 0.92, 26), (1420, 0.25, 26), (1360, 0.42, 22), (1220, 0.45, 25), (900, 0.12, 20)))
    ring(c, (at(3320), top + 0.15), 0.1)
    ring(c, (at(1715), low + 0.08), 0.1)
    c.text((at(3320) - 0.14, top + 0.12), "broad O-H", pos="left", gap=0, color="accent")
    c.label((at(2930) + 0.06, top + 0.26), f("C-H"), pos="right", gap=0)
    c.label((at(1050) + 0.08, top + 0.14), f("C-O"), pos="right", gap=0)
    c.label((at(1715) - 0.14, low + 0.08), f("C=O"), pos="left", gap=0, color="accent")
    c.label((at(2960) + 0.07, low + 0.36), f("C-H"), pos="right", gap=0)
    c.text((at(2200), top + 0.55), "no carbonyl", pos="center", color="muted")
    c.text((at(3400), low + 0.55), "no O-H", pos="center", color="muted")
    axis(c, 0, 4.85, low - 0.2, at, (4000, 3500, 3000, 2500, 2000, 1500, 1000, 500), WAVE)
