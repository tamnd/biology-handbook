"""E1, Chapter 5, fig:e1-05-daphne-map. Panel a: the main islands of the Galapagos from the public coast lines of
Natural Earth (1:10 million, refs/naturalearth2024.yaml), thinned, in kilometres east and north of 90.45 W, 0.6 S. Panel
b: a drawing of Daphne Major from above, about 750 m long, not a survey."""

from _e1_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio.ink import scale_bar

COASTS = [
    [(87.8, -82.4), (79.4, -82.4), (77.1, -84.7), (89.8, -89.2), (93.1, -88.1), (93.0, -85.7)],
    [(7.7, -72.8), (-2.4, -68.6), (-8.2, -78.6), (-2.8, -82.6), (2.0, -83.0), (9.2, -75.5)],
    [(127.1, -9.5), (120.6, -10.0), (115.4, -12.6), (108.3, -21.9), (101.2, -24.4), (100.0, -28.2),
     (94.1, -31.5), (91.3, -36.3), (100.8, -39.7), (114.6, -35.5), (120.5, -25.6), (124.5, -24.4),
     (131.0, -17.8), (132.8, -9.1)],
    [(28.7, 6.9), (23.3, 8.0), (23.1, 11.4), (20.7, 13.0), (4.7, 9.2), (-1.2, 9.6), (-8.6, 3.3),
     (-10.5, -9.1), (-3.7, -11.4), (2.4, -18.1), (12.6, -19.7), (15.2, -16.0), (21.2, -16.0), (28.0, -9.1),
     (30.0, 5.7)],
    [(-105.9, 16.4), (-105.7, 32.5), (-111.9, 38.1), (-114.0, 39.0), (-125.9, 34.8), (-135.6, 35.1),
     (-133.8, 24.4), (-128.7, 16.0), (-117.7, 12.2)],
    [(-12.8, 35.1), (-11.4, 35.8), (-20.3, 44.4), (-36.4, 50.3), (-41.9, 48.5), (-42.5, 43.1), (-47.2, 36.6),
     (-44.4, 36.1), (-41.0, 29.0), (-38.5, 30.0), (-32.3, 27.4), (-17.2, 25.6), (-15.2, 26.3), (-12.0, 32.2),
     (-11.3, 34.2)],
    [(-40.2, -14.5), (-45.6, -10.0), (-45.6, -7.1), (-49.5, -5.4), (-49.3, -2.9), (-56.3, -0.8),
     (-57.6, 3.9), (-60.1, 2.3), (-55.6, 8.7), (-56.3, 19.8), (-61.8, 25.2), (-75.0, 33.4), (-75.5, 36.6),
     (-80.5, 41.4), (-84.5, 65.6), (-88.8, 66.4), (-92.8, 70.5), (-97.2, 82.3), (-99.0, 83.9),
     (-102.3, 83.5), (-111.6, 78.3), (-116.6, 78.6), (-117.4, 74.1), (-128.5, 66.9), (-128.4, 65.2),
     (-123.9, 61.0), (-114.2, 65.5), (-108.3, 63.6), (-106.4, 50.3), (-103.6, 45.8), (-106.2, 45.0),
     (-106.5, 42.7), (-102.8, 38.9), (-103.0, 35.4), (-87.8, 24.9), (-84.5, 12.8), (-79.2, 6.9),
     (-73.1, 4.6), (-70.9, 2.0), (-78.8, -8.8), (-87.3, -6.9), (-95.8, -9.3), (-113.1, -23.1),
     (-117.1, -33.0), (-114.4, -37.3), (-110.8, -38.0), (-109.7, -44.2), (-105.7, -46.6), (-79.0, -47.9),
     (-60.5, -40.5), (-53.3, -41.2), (-47.9, -34.4), (-45.5, -35.1), (-45.7, -30.3), (-42.2, -19.4),
     (-38.0, -17.1)],
    [(-7.1, 98.3), (-0.5, 96.5), (4.7, 101.4), (1.5, 105.4), (-6.1, 107.0), (-10.3, 103.9), (-10.5, 101.4)],
    [(-38.7, 139.5), (-39.5, 130.4), (-34.6, 128.4), (-32.8, 131.9), (-34.2, 137.0)],
]

DAPHNE = ((-90.3719 + 90.45) * 111.3, (-0.4222 + 0.6) * 111.3)       # 90.3719 W, 0.4222 S
RIM = [(-375, -10), (-340, 110), (-230, 200), (-60, 245), (120, 235), (280, 170), (365, 60), (370, -60), (290, -170),
       (130, -235), (-60, -245), (-230, -200), (-335, -110)]


@figure("e1-05-daphne-map", size=(w(0.95), 2.75), panels=2, aspect="equal", share=False, ratios=(1.55, 1),
        alt="Two panels. Panel a is a map of the main islands of the Galápagos, with the coasts drawn as shapes:"
            " Isabela, the largest, in the west, then Santiago, Santa Cruz and San Cristóbal towards the east. A dot"
            " north of Santa Cruz marks Daphne Major. A scale bar shows 50 kilometres, and an arrow points north. Panel"
            " b is a drawing of Daphne Major from above: an oval island with a crater, and a scale bar of 200 metres."
            " The long axis is about 750 metres.")
def daphne_map(a, b):
    for ring in COASTS:
        a.polygon(ring, fill=tint("ink", 0.82), color="ink", width=0.7)
    a.point(DAPHNE, color="accent", r=2.4)
    a.segment((DAPHNE[0] + 3, DAPHNE[1] + 4), (24, 47), color="ink", width=0.6)
    a.text((24, 47), "Daphne Major", pos="above right", gap=1)
    a.text((-105, -30), "Isabela", pos="right")
    a.text((-26, 52), "Santiago", pos="above")
    a.text((8, -26), "Santa Cruz", pos="below")
    a.text((118, -44), "San Cristóbal", pos="below")
    scale_bar(a, (-120, -85), 50, text="50 kilometres")
    a.arrow((128, 48), (128, 78), color="ink", width=1.1)
    a.text((128, 78), "north", pos="above", gap=1)
    a.caption = "the Galápagos"
    b.spline(RIM, closed=True, fill=tint("ink", 0.82), color="ink", width=1.0)
    b.spline([(0.76 * x - 10, 0.76 * y + 5) for x, y in RIM], closed=True, color="muted", width=0.8)
    b.spline([(0.5 * x - 15, 0.5 * y + 10) for x, y in RIM], closed=True, fill=tint("ink", 0.62), color="ink",
             width=0.8)
    b.text((-15, 10), "crater", pos="center")
    scale_bar(b, (-100, -330), 200, text="200 metres")
    b.caption = "Daphne Major from above"
