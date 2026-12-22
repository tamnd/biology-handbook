"""C1, Chapter 1, fig:abbe-limit. The smallest distance a light microscope can resolve, d = lambda/(2 NA), against the

wavelength of the light, for three objectives. From Abbe's law (abbe1873).
"""

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import figure

NAS = (0.25, 0.65, 1.4)
GREEN, BEST = 550, 1.4
POINT = round(GREEN / (2 * BEST))                 # 550 / (2 * 1.4)
assert POINT == 196


@figure("c1-01-abbe-limit", size=(w(0.8), 3.0), aspect="auto",
        alt="A chart of the smallest resolved distance d against the wavelength of light, for three numerical"
            " apertures 0.25, 0.65 and 1.4, as three straight lines through the origin. A vertical band marks visible"
            " light from 400 to 700 nanometres. A dot in the accent colour on the best line, at 550 nanometres, sits"
            " at about 196 nanometres, close to 0.2 micrometres.")
def abbe_limit(c):
    x0, x1, y1 = 300, 760, 800
    c.region([(400, 0), (700, 0), (700, y1), (400, y1)], color="muted")
    c.text((550, y1), "visible light", pos="below", size="footnotesize", color="mutedtext")
    c.axes(x0, x1, 0, y1, xlabel="", ylabel="", xticks=[300, 400, 500, 600, 700],
           yticks=[0, 200, 400, 600, 800], origin=(x0, 0))
    c.text((x1, 0), "wavelength (nm)", pos="above left", size="footnotesize")
    c.text((x0, y1), "d (nm)", pos="right", size="footnotesize")
    for na in NAS:
        slope = 1 / (2 * na)
        xa, ya = x0, slope * x0
        xb, yb = x1, slope * x1
        if yb > y1:                                   # clip the steep lines to the top of the box
            xb, yb = y1 / slope, y1
        c.segment((xa, ya), (xb, yb), color="ink", width=1.0)
        if yb < y1 - 20:                              # the line leaves by the right edge
            c.label((xb, yb), rf"\mathrm{{NA}}={na:g}", pos="right", size="footnotesize")
        else:                                         # the steep line leaves by the top
            c.label((xa + 20, slope * (xa + 20)), rf"\mathrm{{NA}}={na:g}", pos="left", size="footnotesize")
    c.point((GREEN, POINT), color="accent", r=2.6)
    c.segment((GREEN, 0), (GREEN, POINT), color="muted", width=0.5, dash="dashed")
    c.text((GREEN + 10, POINT + 30), "196 nm,", pos="right", size="footnotesize", color="accent")
    c.text((GREEN + 10, POINT - 18), "about 0.2 µm", pos="right", size="footnotesize", color="accent")
