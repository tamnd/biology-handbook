"""F9, Chapter 4, fig:f9-04-voyages. Five voyages of plants and names on a map in degrees (equal steps for longitude and
latitude), and a table of names. The coast lines are those of today (Natural Earth, 1:110 million). The routes are
simple curves between the places, not courses that were sailed."""

from _f9_04 import CODE, w, words  # noqa: F401
from _f9_04_coast import LAND
from bhb.figlib import figure

W, H = w(1), 3.58
LON0, LON1, LAT1 = -100, 217, 62
K = W / (LON1 - LON0)          # inches for one degree
FOOT = 1.72                    # the height of the lower edge of the map
LAND_FILL = "#E3E6EA"
PLACES = {"whydah": (2.1, 6.4), "kingston": (-76.8, 18.0), "portobelo": (-79.7, 9.6), "london": (-0.1, 51.5),
          "amsterdam": (4.9, 52.4), "surinam": (-55.2, 5.8), "cochin": (76.3, 10.0), "tahiti": (210.6, -17.6),
          "newzealand": (178.0, -38.6), "batavia": (106.8, -6.1)}
ROUTES = [
    (1, ["whydah", (-8, 0), (-35, 6), (-60, 15), "kingston"], (-24, 2.7)),
    (2, ["kingston", (-63, 24.5), (-50, 36), (-28, 46), "london"], (-41, 41.2)),
    (3, ["surinam", (-44, 18), (-30, 34), (-11, 47.5), "amsterdam"], (-37, 26.5)),
    (4, ["cochin", (62, -12), (42, -32), (18, -39), (-6, -20), (-22, 8), (-20, 30), (-8, 46.5), "amsterdam"],
     (3, -28.5)),
    (5, ["tahiti", (196, -34), "newzealand"], (196, -34)),
    (0, ["newzealand", (165, -37), (154, -30), (148, -15), (138, -10), (122, -9.5), "batavia"], None)]
LABELS = [("whydah", 4, 5.5, "Whydah", "right"), ("kingston", -83, 25.5, "Kingston", "center"),
          ("portobelo", -82, 2.5, "Portobelo", "center"), ("london", -3, 56, "London", "left"),
          ("amsterdam", 7, 55, "Amsterdam", "right"), ("surinam", -47, -3.5, "Surinam", "center"),
          ("cochin", 79, 11, "Cochin", "right"), ("tahiti", 209, -10.5, "Tahiti", "center"),
          ("newzealand", 176, -46, "New Zealand", "center"),
          ("batavia", 104, -15, "Batavia (Jakarta)", "center")]
TABLE = [("James Petiver", "a captain who sold enslaved people"),
         ("Hans Sloane", "Africans who grew plants in gardens"),
         ("Maria Sibylla Merian", "Indigenous people, enslaved Africans"),
         ("Hendrik van Rheede", "Itti Achudem, physicians, servants"),
         ("Daniel Solander", "Tupaia, and Māori who said the names")]


def p(lon, lat):
    return (K * (lon - LON0), H - K * (LAT1 - lat))


@figure("f9-04-voyages", size=(W, H), aspect="equal", alt="A map from the Caribbean to Tahiti with today's coast lines and five numbered routes. One, thick: "
             "a slave ship, 1716, Whydah to Kingston and Portobelo. Two: Jamaica to London, 1689. Three: Surinam "
             "to Amsterdam, 1701. Four: Cochin round Africa to Amsterdam, 1678. Five: Tahiti to New Zealand and "
             "Batavia, now Jakarta, 1769 to 1770. A table below sets the name on the title page or label beside "
             "those who knew, carried or fetched.")
def voyages(c):
    c.view(0, W, 0, H)
    for ring in LAND:
        c.polygon([p(*q) for q in ring], fill=LAND_FILL, color=None)
    for n, way, _ in ROUTES:
        pts = [p(*(PLACES[q] if isinstance(q, str) else q)) for q in way]
        first = n == 1
        c.spline(pts, color="accent" if first else "ink", width=2.6 if first else 1.0,
                 arrow="" if first or n == 5 else "->")
    c.path([p(*PLACES["kingston"]), p(*PLACES["portobelo"])], color="accent", width=2.0, arrow="->")
    for q in PLACES.values():
        c.point(p(*q), color="ink", r=1.7)
    for _, lon, lat, name, pos in LABELS:
        c.text(p(lon, lat), "\\strut " + name, pos=pos, size="footnotesize", color="ink")
    for n, _, at in ROUTES:
        if at:
            mark(c, *p(*at), n)
    # the table
    c.segment((0, FOOT - 0.42), (W, FOOT - 0.42), color="muted", width=0.6)
    words(c, 0.26, FOOT - 0.29, ["title page or label"], pos="right")
    words(c, 2.3, FOOT - 0.29, ["who knew, carried or fetched"], pos="right")
    for k, (name, others) in enumerate(TABLE):
        y = FOOT - 0.58 - 0.23 * k
        mark(c, 0.12, y, k + 1)
        words(c, 0.26, y, [name], color="ink", pos="right")
        words(c, 2.3, y, [others], color="ink", pos="right")


def mark(c, x, y, n):
    c.circle((x, y), 0.092, color="accent" if n == 1 else "ink", width=1.0, fill="white")
    c.text((x, y), str(n), pos="center", size="footnotesize", color="accent" if n == 1 else "ink")
