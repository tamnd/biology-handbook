"""L1, Chapter 2, fig:l1-02-rain-by-latitude. The mean rain on land in a year in bands of 5 degrees of latitude, 1991 to
2020, from PREC/L (extract/rain-by-latitude.csv). The band at 57.5 south has 13 squares and is left out."""

from _l1_02 import CODE, table, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

ROWS = [(float(r["lat_mid"]), float(r["rain_mm"]), int(r["squares"])) for r in table("rain-by-latitude.csv")]
BANDS = sorted((a, b) for a, b, n in ROWS if n > 50)


@figure("l1-02-rain-by-latitude", size=(w(0.95), 2.55), aspect="auto",
        alt="A bar chart of the mean rain on land for each 5 degrees of latitude, from 55 degrees south to 85"
            " degrees north. The bars are tallest beside the equator, at 2,166 millimetres. They are low near 30"
            " degrees on both sides, at 540 to 580, rise again to about 1,000 south of 40 degrees south, and fall"
            " below 200 near the north pole.")
def by_latitude(c):
    f = ph.Frame(c, (-60, 90), (0, 2400))
    f.axes("", "", xticks=(-60, -30, 0, 30, 60, 90), yticks=(0, 500, 1000, 1500, 2000),
           xticklabels=(r"60^\circ", r"30^\circ", r"0^\circ", r"30^\circ", r"60^\circ", r"90^\circ"),
           yticklabels=["", "", "", "", ""], grid=False, over=(0, 60))
    for y, t in ((0, "0"), (500, "500"), (1000, "1,000"), (1500, "1,500"), (2000, "2,000")):
        c.text((-60, y), t, pos="left", gap=5, size="footnotesize")
    for lat, rain in BANDS:
        hot = abs(lat) <= 5 or 22 < abs(lat) < 38
        c.polygon([(lat - 2.1, 0), (lat + 2.1, 0), (lat + 2.1, rain), (lat - 2.1, rain)],
                  fill="accent!55" if hot else "ink!18", color="ink", width=0.6)
    c.text((-60, 2470), "rain in a year (mm)", pos="above right", gap=2, color="mutedtext")
    c.text((-45, 0), "\\strut south", pos="below", gap=16, color="mutedtext")
    c.text((15, 0), "\\strut latitude", pos="below", gap=16, color="mutedtext")
    c.text((75, 0), "\\strut north", pos="below", gap=16, color="mutedtext")
    c.text((9, 2130), "rising air", pos="right", gap=2)
    c.text((-30, 860), "sinking air", pos="above", gap=2)
    c.text((36, 860), "sinking air", pos="above", gap=2)
