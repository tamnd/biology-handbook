"""F5, Chapter 13, fig:f5-13-radius (01-the-muskrat-draws-a-straight-line.md). The radius of a circle with the area of
the range of the muskrat, for each year on the map, with the straight line of the text. Data: data/F5/muskrat-map."""

from _f5_13 import CODE, Plot, radii, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.1


@figure("f5-13-radius", size=(W, H), aspect="equal",
        alt="Radius in kilometres against the year. Twelve filled dots rise from 4.5 km in 1905 to 251.9 km in 1927, close"
            " to a straight line named 11.3 km each year. Ten open dots, for 1916 to 1919 and 1921 to 1926, lie on the"
            " line or up to 20 km below it.")
def radius(c):
    c.view(0, W, 0, H)
    p = Plot(c, (1904, 1928), (0, 260), (0.5, 0.52, 5.05, 2.68))
    p.axes((1905, 1910, 1915, 1920, 1925), (0, 50, 100, 150, 200, 250), "year", "radius of the range in km")
    p.line((1905.2, 1927.6), (0, 11.3 * 22.4), color="ink", width=1.0)
    for year, r, whole in radii():
        c.circle(p(year, r), 0.042, color="ink", width=0.9, fill="ink" if whole else "white", n=20)
    c.text((p(1918.9, 0)[0], p(0, 178)[1]), "11.3 km each year", pos="left")
    for y, fill, words in ((92, "ink", "whole border on the map"), (62, "white", "a part may be missing")):
        q = p(1916.8, y)
        c.circle(q, 0.042, color="ink", width=0.9, fill=fill, n=20)
        c.text((q[0] + 0.08, q[1]), words, pos="right")
