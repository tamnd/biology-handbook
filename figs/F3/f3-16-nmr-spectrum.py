"""F3, Chapter 16, fig:nmr-spectrum. The hydrogen NMR spectrum of ethanol: three signals, a quartet and a triplet."""

from _f3_16 import CODE, ppm_pos, stick, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A nuclear magnetic resonance spectrum on an axis marked parts per million, running from about 5 on the left"
       " down to 0 on the right, with a reference line at 0 labelled TMS. Three signals stand up from the baseline. A"
       " quartet of four lines near 3.7 is labelled CH2, next to oxygen, area 2. A single line near 2.5 is labelled"
       " OH, area 1. A triplet of three lines near 1.2 is labelled CH3, area 3. Under each signal a small step shows"
       " its area, in the ratio 2 to 1 to 3. A caption reads three signals: the CH2 is a quartet, the CH3 a triplet,"
       " and the areas count the hydrogens.")


def multiplet(c, ppm, n, h, y0, label, area):
    x = ppm_pos(ppm)
    span = 0.12 * (n - 1)
    for i in range(n):
        stick(c, x - span / 2 + i * 0.12, h, y0=y0, color="ink", width=1.2)
    c.label((x, y0 + h), label, pos="above", size="scriptsize", color="ink")
    c.text((x, y0 - 0.12), f"area {area}", pos="below", size="scriptsize", color="accent")


@figure("f3-16-nmr-spectrum", size=(w(0.95), 3.1), aspect="auto", alt=ALT)
def nmr_spectrum(c):
    y0 = 0.6
    c.path([(0, y0), (10.4, y0)], color="ink", width=0.6, arrow="->")
    c.label((10.4, y0), r"\text{shift}/\mathrm{ppm}", pos="below", size="footnotesize", gap=3)
    for ppm in (5, 4, 3, 2, 1, 0):
        x = ppm_pos(ppm)
        c.segment((x, y0), (x, y0 - 0.08), color="ink", width=0.5)
        c.text((x, y0 - 0.08), str(ppm), pos="below", size="footnotesize", color="ink")
    multiplet(c, 3.7, 4, 1.4, y0, r"\mathrm{CH_2}", 2)
    multiplet(c, 2.5, 1, 1.0, y0, r"\mathrm{OH}", 1)
    multiplet(c, 1.2, 3, 1.5, y0, r"\mathrm{CH_3}", 3)
    # the reference line at 0 ppm
    stick(c, ppm_pos(0), 0.5, y0=y0, color="muted", width=1.0)
    c.text((ppm_pos(0), y0 + 0.5), "TMS", pos="above", size="scriptsize", color="mutedtext")
    c.text((5, y0 + 2.2), "CH2 a quartet, CH3 a triplet; the areas count the hydrogens",
           pos="center", size="scriptsize", color="ink")
