"""F12, Chapter 13, fig:f12-13-thermostat (section 4). A fever in four steps: the target and the temperature of the blood."""

from _f12_13 import FAINT, PALE, RED, SOFT, closed, face, hair, line, oval, put, thermometer, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.58
TICKS = (37, 38, 39)


def base(c, now, target):
    c.view(-1.27, 1.27, -0.70, 0.70)
    c.polygon([(-1.24, -0.68), (1.24, -0.68), (1.24, 0.68), (-1.24, 0.68)], fill="white", color="muted", width=0.7)
    return thermometer(c, -0.78, -0.36, 0.46, now, target, wide=0.12, ticks=TICKS)


def shoulders(c, x, y, fill):
    c.polygon(closed((x - 0.44, y - 0.33), (x - 0.36, y - 0.02), (x - 0.16, y + 0.12), (x + 0.22, y + 0.13), (x + 0.42, y - 0.02), (x + 0.50, y - 0.33)), fill=fill, color="ink", width=1.0)


def change(c, at, a, b):
    """An arrow beside the column from the temperature a to b."""
    c.arrow((-0.44, at(a)), (-0.44, at(b)), color="ink", width=1.8)


@figure("f12-13-thermostat", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels, each with a thermometer and a person. A red mark at the thermometer is the target. Panel a: the mark has moved up to 39, and the column stands at 37. Panel b: the "
            "person shivers under a blanket, and the column has climbed to 38. Panel c: the column and the mark are both at 39, and the person lies still. Panel d: the mark is back at 37, "
            "the column is at 38 and falling, and drops of sweat stand on the face.")
def strip(a, b, d, e):
    # a: the mark goes up
    at = base(a, 37, 39)
    a.arrow((-0.44, at(37)), (-0.44, at(39)), color="accent", width=1.8)
    shoulders(a, 0.46, -0.35, PALE)
    q = put(0.44, 0.13, 0.86)
    face(a, q)
    hair(a, q, SOFT)
    line(a, *q([(-0.36, 0.13), (-0.31, 0.155), (-0.25, 0.13)]), width=1.0)
    a.caption = "the target goes up"
    # b: under a blanket, with marks of shivering
    at = base(b, 38, 39)
    change(b, at, 37, 38)
    q = put(0.46, 0.08, 0.80)
    b.polygon(closed((0.02, -0.67), (0.00, -0.42), (0.20, -0.22), (0.30, -0.06), (0.24, 0.26), (0.30, 0.50), (0.54, 0.60), (0.80, 0.50), (0.92, 0.20), (0.94, -0.10), (1.08, -0.40), (1.08, -0.67)), fill=RED,
              color="ink", width=1.1)
    face(b, q)
    b.polygon(closed((0.30, 0.46), (0.40, 0.36), (0.56, 0.38), (0.68, 0.22), (0.64, -0.06), (0.50, -0.28), (0.24, -0.34), (0.02, -0.52), (0.02, -0.67), (1.08, -0.67), (1.08, -0.40), (0.94, -0.10),
                     (0.92, 0.20), (0.80, 0.50), (0.54, 0.60)), fill=RED, color="ink", width=1.1)
    line(b, *q([(-0.37, 0.15), (-0.31, 0.17), (-0.25, 0.13)]), width=1.0)
    for x, y in ((-0.02, 0.36), (-0.12, 0.02), (-0.14, -0.30)):
        b.path([(x, y), (x + 0.05, y + 0.05), (x, y + 0.10), (x + 0.05, y + 0.15)], color="ink", width=1.1)
    for x, y in ((1.12, 0.26), (1.14, -0.08)):
        b.path([(x, y), (x + 0.05, y + 0.05), (x, y + 0.10), (x + 0.05, y + 0.15)], color="ink", width=1.1)
    b.caption = "you freeze and shiver"
    # c: lies still
    base(d, 39, 39)
    d.polygon(closed((-0.32, -0.42), (-0.34, -0.20), (-0.10, -0.14), (0.26, -0.18), (0.32, -0.36), (0.20, -0.44)), fill=FAINT, color="ink", width=0.9)
    q = put(-0.02, 0.07, 0.62, 80, True)
    face(d, q, "shut")
    hair(d, q, SOFT)
    d.polygon(closed((0.27, -0.44), (0.24, -0.16), (0.34, 0.06), (0.60, 0.12), (0.86, 0.06), (1.08, 0.02), (1.16, -0.16), (1.16, -0.44)), fill=RED, color="ink", width=1.0)
    d.polygon([(-0.40, -0.44), (1.17, -0.44), (1.17, -0.60), (-0.40, -0.60)], fill="white", color="ink", width=0.9)
    d.caption = "hot and steady"
    # d: the mark is back, sweat
    at = base(e, 38, 37)
    change(e, at, 39, 38)
    shoulders(e, 0.46, -0.35, "white")
    q = put(0.44, 0.13, 0.86)
    face(e, q)
    hair(e, q, SOFT)
    for u, v in ((-0.30, 0.20), (-0.20, 0.13), (-0.17, -0.02), (-0.22, -0.16), (-0.10, -0.26), (-0.02, 0.05), (-0.03, -0.12)):
        x, y = q([(u, v)])[0]
        e.polygon(closed((x, y + 0.055), (x + 0.024, y), (x, y - 0.026), (x - 0.024, y), n=5), fill=PALE, color="ink", width=0.8)
    for x, y in ((-0.20, 0.10), (-0.24, -0.28)):
        e.polygon(oval(x, y, 0.022, 0.032, n=16), fill=PALE, color="ink", width=0.8)
    e.caption = "the target falls: you sweat"
