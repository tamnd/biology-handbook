"""E4, Chapter 14, fig:e4-14-crater-map (02-the-search-for-the-crater.md). The Gulf of Mexico with the crater at its true size and five places with the
layer. The coast is that of today, from Natural Earth. One degree east is drawn as 0.85 of a degree north, as at 32 degrees."""

import math

from _coast_e4_14 import RINGS
from _e4_14 import SEA, crater_rings, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio.ink import scale_bar

W, H = w(1), 3.5
DEG = 3.3 / 36                   # inches for one degree north
KM = DEG / 111.2
SITES = [
    (1, -103.6, 46.0, ["Tanis:", "fishes with beads"]),
    (2, -104.5, 37.0, ["Raton Basin:", "iridium in coal"]),
    (3, -96.8, 31.1, ["Brazos River:", "sand of a wave"]),
    (4, -98.7, 23.2, ["Mimbral:", "beads of glass"]),
    (5, -72.6, 18.4, ["Beloc:", "beads of glass"]),
]


def at(lon, lat):
    return (0.08 + (lon + 108) * DEG * math.cos(math.radians(32)), 0.1 + (lat - 14) * DEG)


@figure("e4-14-crater-map", size=(W, H), aspect="equal",
        alt="A map of the Gulf of Mexico and the lands round it today. A double ring, 180 kilometres wide, lies half on the north coast of Yucatán and half in the sea. Five numbered "
            "dots mark places with the layer, and a key at the right says what was found at each.")
def crater_map(c):
    c.view(0, W, 0, H)
    a, b = at(-108, 14), at(-68, 50)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=SEA, color=None)
    for ring in RINGS:
        c.polygon([at(*p) for p in ring], fill=tint("muted", 0.82), color="muted", width=0.6)
    c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=None, color="ink", width=0.9)
    x, y = at(-89.5, 21.3)
    crater_rings(c, x, y, 90 * KM, width=1.1)
    x1 = b[0] + 0.24
    line_y = 3.3
    c.segment((x + 90 * KM, y + 0.03), (x + 0.24, y + 0.3), color="accent", width=0.9)
    say(c, x + 0.2, y + 0.4, "Chicxulub", color="accent")
    for k, lon, lat, words in SITES:
        p = at(lon, lat)
        c.circle(p, 0.095, fill="white", color="ink", width=1.0, n=36)
        say(c, p[0], p[1], str(k))
        c.circle((x1, line_y), 0.095, fill="white", color="ink", width=1.0, n=36)
        say(c, x1, line_y, str(k))
        say(c, x1 + 0.17, line_y, words, pos="right")
        line_y -= 0.5
    crater_rings(c, x1, 0.72, 0.09, width=1.1)
    say(c, x1 + 0.17, 0.72, ["crater,", "180 km wide"], pos="right")
    scale_bar(c, (x1 - 0.05, 0.25), 500 * KM, text="500 km")
