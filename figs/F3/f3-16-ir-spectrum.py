"""F3, Chapter 16, fig:ir-spectrum. An alcohol and a ketone read side by side on the wavenumber scale."""

from _f3_16 import CODE, dip, w, wn_pos  # noqa: F401
from bhb.figlib import figure

ALT = ("Two infrared spectra one above the other, each a trace of transmittance that dips downward, on a wavenumber"
       " axis from 4000 on the left to 500 on the right. The top trace, labelled an alcohol, has a broad deep dip"
       " near 3300 ringed and labelled broad O-H, a dip near 2900 for C-H, and a dip near 1050 for C-O, with no dip"
       " near 1715. The bottom trace, labelled a ketone, has a sharp deep dip near 1715 ringed and labelled C=O, a"
       " dip near 2900 for C-H, and no broad dip near 3300. A caption reads the alcohol shows a broad O-H and no"
       " carbonyl; the ketone shows a sharp carbonyl and no O-H.")


def trace(c, top, bands):
    c.path([(0, top), (3.6, top)], color="ink", width=1.0)
    for wn, depth, kind, lab, ring in bands:
        x = wn_pos(wn)
        if kind == "broad":
            c.spline([(x - 0.45, top), (x - 0.2, top - depth), (x, top - depth),
                      (x + 0.2, top - depth), (x + 0.45, top)], color="ink", width=1.0)
        else:
            dip(c, x, depth, top, half=0.1, color="ink", width=1.0)
        if ring:
            c.circle((x, top - depth + 0.1), 0.22, color="accent", width=0.9)
        c.text((x, top - depth), lab, pos="below", size="scriptsize", color="accent" if ring else "mutedtext")


@figure("f3-16-ir-spectrum", size=(w(0.95), 3.4), aspect="auto", alt=ALT)
def ir_spectrum(c):
    trace(c, 4.7, [(3300, 0.8, "broad", "broad O-H", True), (2900, 0.3, "sharp", "C-H", False),
                   (1050, 0.5, "sharp", "C-O", False)])
    c.text((0.3, 4.9), "an alcohol", pos="right", size="footnotesize", color="ink")
    trace(c, 2.2, [(2900, 0.3, "sharp", "C-H", False), (1715, 0.9, "sharp", "C=O", True)])
    c.text((0.3, 2.4), "a ketone", pos="right", size="footnotesize", color="ink")
    # the shared wavenumber scale at the foot
    c.path([(0, 0.4), (3.6, 0.4)], color="ink", width=0.6, arrow="->")
    c.label((3.6, 0.4), r"\text{wavenumber}/\mathrm{cm^{-1}}", pos="below", size="footnotesize", gap=3)
    for wn in (4000, 3000, 2000, 1000, 500):
        x = wn_pos(wn)
        c.segment((x, 0.4), (x, 0.32), color="ink", width=0.5)
        c.text((x, 0.32), str(wn), pos="below", size="footnotesize", color="ink")
