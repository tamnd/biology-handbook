"""L1, Chapter 4, fig:l1-04-two-jobs (02-an-address-and-a-job.md). The pair of Elton (refs/elton1927.yaml): the arctic fox
and the spotted hyaena, each with a large hunter, its prey and an egg. Not to one scale."""

import math

from _l1_04 import CODE, eye, fox, leg, oval, w, whole, words  # noqa: F401
from bhb.figlib import figure, tint

WARM = tint("ink", 0.7)


def bear(c, x, y, s, facing=1):
    body = [(-1.15, 0.95), (-0.95, 1.35), (-0.4, 1.42), (0.3, 1.3), (0.95, 1.25), (1.05, 0.95), (0.8, 0.62), (0.0, 0.58),
            (-0.8, 0.55), (-1.1, 0.7)]
    neck = [(0.6, 1.3), (1.2, 1.32), (1.55, 1.36), (1.62, 1.1), (1.2, 0.98), (0.8, 0.8)]
    head = [(1.35, 1.3), (1.55, 1.46), (1.78, 1.42), (2.12, 1.26), (2.16, 1.16), (1.95, 1.08), (1.55, 1.06)]
    ear = oval(1.52, 1.45, 0.07, 0.07, 0, 8)
    legs = [leg(-0.88, 0.95, a=0.24, b=0.15), leg(-0.5, 0.8, a=0.2, b=0.14, lean=0.08),
            leg(0.55, 0.9, a=0.2, b=0.14, lean=-0.04), leg(0.86, 0.9, a=0.2, b=0.14, lean=0.08)]
    whole(c, x, y, s, legs + [body, neck, head, ear], "white", facing)
    eye(c, x, y, s, 1.76, 1.33, facing)
    c.circle((x + facing * s * 2.14, y + 1.2 * s), 0.05 * s, fill="ink", color=None)


def seal(c, x, y, s):
    body = [(-1.4, 0.2), (-0.9, 0.42), (-0.2, 0.6), (0.6, 0.62), (1.05, 0.72), (1.3, 0.62), (1.42, 0.44), (1.2, 0.28),
            (0.7, 0.06), (0.0, 0.0), (-0.8, 0.06)]
    hind = [(-1.25, 0.24), (-1.62, 0.46), (-1.85, 0.42), (-1.66, 0.22), (-1.9, 0.06), (-1.6, 0.02), (-1.25, 0.12)]
    whole(c, x, y, s, [hind, body], tint("ink", 0.6))
    c.spline([(x + s * a, y + s * b) for a, b in ((0.5, 0.26), (0.72, 0.18), (0.62, -0.06), (0.34, -0.08), (0.3, 0.06))],
             color="ink", width=0.8, closed=True, fill=tint("ink", 0.45))
    eye(c, x, y, s, 1.17, 0.54, r=0.05)
    for k in (-1, 0, 1):
        c.segment((x + s * 1.34, y + s * 0.42), (x + s * 1.56, y + s * (0.38 + 0.08 * k)), color="ink", width=0.4)


def lion(c, x, y, s, facing=1):
    body = [(-1.1, 1.0), (-0.85, 1.26), (0.0, 1.2), (0.7, 1.3), (0.95, 1.0), (0.75, 0.7), (0.0, 0.68), (-0.8, 0.72),
            (-1.08, 0.82)]
    legs = [leg(-0.92, 0.95, a=0.2, b=0.09), leg(-0.6, 0.85, a=0.16, b=0.09, lean=0.06), leg(0.55, 0.9, a=0.14, b=0.09),
            leg(0.8, 0.9, a=0.14, b=0.09, lean=0.06)]
    c.spline([(x + facing * s * a, y + s * b) for a, b in ((-1.05, 1.1), (-1.35, 0.95), (-1.42, 0.55), (-1.6, 0.36))],
             color="ink", width=1.8)
    c.spline([(x + facing * s * a, y + s * b) for a, b in oval(-1.64, 0.32, 0.12, 0.07, 40, 10)], color="ink", width=0.6,
             closed=True, fill="ink")
    whole(c, x, y, s, legs + [body], WARM, facing)
    mane = [(0.42, 1.2), (0.6, 1.58), (0.98, 1.78), (1.36, 1.66), (1.42, 1.36), (1.3, 1.0), (1.0, 0.76), (0.62, 0.8)]
    whole(c, x, y, s, [mane], tint("ink", 0.35), facing)
    face = [(1.06, 1.52), (1.34, 1.6), (1.52, 1.48), (1.76, 1.36), (1.78, 1.2), (1.58, 1.1), (1.24, 1.12), (1.06, 1.28)]
    whole(c, x, y, s, [face, oval(1.12, 1.62, 0.09, 0.09, 0, 8)], WARM, facing)
    eye(c, x, y, s, 1.46, 1.42, facing, r=0.045)


def zebra(c, x, y, s):
    body = [(-1.0, 1.15), (-0.7, 1.42), (0.0, 1.32), (0.62, 1.42), (0.86, 1.15), (0.6, 0.85), (0.0, 0.78), (-0.7, 0.86)]
    neck = [(0.4, 1.36), (0.8, 1.85), (1.02, 2.08), (1.26, 1.96), (1.04, 1.5), (0.84, 1.05)]
    head = [(0.88, 2.0), (1.04, 2.18), (1.24, 2.1), (1.66, 1.72), (1.66, 1.58), (1.5, 1.56), (1.12, 1.82)]
    ear = [(0.96, 2.1), (0.94, 2.36), (1.04, 2.34), (1.1, 2.14)]
    legs = [leg(-0.8, 1.05, a=0.15, b=0.06, toe=0.05), leg(-0.55, 1.0, a=0.13, b=0.06, lean=0.05, toe=0.05),
            leg(0.45, 1.0, a=0.11, b=0.06, toe=0.05), leg(0.7, 1.05, a=0.11, b=0.06, lean=0.05, toe=0.05)]
    whole(c, x, y, s, legs + [body, neck, head, ear], "white")

    def band(*pts):
        c.spline([(x + s * a, y + s * b) for a, b in pts], color="ink", width=1.4)
    for a in (-0.42, -0.2, 0.02, 0.24, 0.46):
        band((a, 1.32), (a + 0.03, 1.1), (a - 0.02, 0.86))
    for k in range(2):
        band((-0.66 - 0.02 * k, 1.34 - 0.18 * k), (-0.72 - 0.02 * k, 1.12 - 0.16 * k), (-0.94, 1.02 - 0.14 * k))
    for a, b in ((0.56, 1.52), (0.68, 1.7), (0.81, 1.86)):
        band((a, b), (a + 0.38, b - 0.2))
    band((1.18, 2.08), (1.2, 1.84))
    band((1.32, 2.0), (1.3, 1.74))
    c.spline([(x + s * a, y + s * b) for a, b in ((0.4, 1.44), (0.66, 1.82), (0.92, 2.1))], color="ink", width=2.2)
    for a in (-0.8, -0.5, 0.45, 0.75):
        for b in (0.6, 0.42):
            band((a - 0.08, b), (a + 0.08, b))
    eye(c, x, y, s, 1.2, 1.99, r=0.045)
    c.spline([(x + s * a, y + s * b) for a, b in ((-0.98, 1.2), (-1.12, 0.95), (-1.1, 0.62))], color="ink", width=1.6)


def hyaena(c, x, y, s):
    body = [(-0.95, 0.82), (-0.7, 1.02), (0.0, 1.16), (0.6, 1.36), (0.9, 1.16), (0.76, 0.76), (0.1, 0.62), (-0.7, 0.6)]
    neck = [(0.4, 1.3), (0.9, 1.6), (1.2, 1.6), (1.2, 1.22), (0.86, 0.9)]
    head = [(0.94, 1.5), (1.14, 1.7), (1.36, 1.66), (1.64, 1.46), (1.66, 1.28), (1.4, 1.2), (1.06, 1.24)]
    ears = [oval(1.06, 1.72, 0.1, 0.12, 10, 10), oval(1.24, 1.74, 0.08, 0.1, -10, 10)]
    tail = [(-0.88, 0.9), (-1.08, 0.8), (-1.16, 0.44), (-1.04, 0.42), (-0.96, 0.64), (-0.82, 0.74)]
    legs = [leg(-0.76, 0.8, a=0.16, b=0.07), leg(-0.5, 0.74, a=0.13, b=0.07, lean=0.05), leg(0.52, 0.95, a=0.13, b=0.07),
            leg(0.78, 1.0, a=0.12, b=0.07, lean=0.05)]
    whole(c, x, y, s, legs + [tail, body, neck, head] + ears, WARM)
    for a, b in ((-0.66, 0.86), (-0.42, 0.98), (-0.44, 0.76), (-0.16, 1.02), (-0.18, 0.8), (0.1, 0.98), (0.14, 0.74),
                 (0.36, 1.14), (0.38, 0.9), (0.62, 1.2), (0.66, 0.96), (0.86, 1.36), (-0.7, 0.66)):
        c.circle((x + s * a, y + s * b), 0.055 * s, fill="ink", color=None)
    eye(c, x, y, s, 1.36, 1.5, r=0.045)
    c.circle((x + s * 1.66, y + s * 1.4), 0.05 * s, fill="ink", color=None)


def egg(c, x, y, a, b, marks, blunt=0.3):
    """An egg on its side, with its blunt end to the left."""
    pts = [(x + a * math.cos(t), y + b * math.sin(t) * (1 - blunt * math.cos(t)))
           for t in (2 * math.pi * k / 28 for k in range(28))]
    c.spline(pts, color="ink", width=0.9, closed=True, fill="white")
    for u, v, r in marks:
        c.circle((x + a * u, y + b * v), r, fill="ink", color=None)


@figure("l1-04-two-jobs", size=(w(0.95), 3.2), panels=2, cols=2, aspect="equal",
        alt="Two panels with the same plan. Panel a, in the Arctic: arrows go from a seal to a polar bear and to a small"
            " fox, and from the egg of a guillemot to the fox. Panel b, in East Africa: arrows go from a zebra to a lion"
            " and to a spotted hyaena, and from the egg of an ostrich to the hyaena.")
def two_jobs(a, b):
    for c in (a, b):
        c.view(0, 10, 0, 11.2)
        c.arrow((2.7, 4.0), (2.7, 6.25), color="accent", width=1.6)
        c.arrow((4.75, 2.9), (6.1, 4.35), color="accent", width=1.6)
        c.arrow((8.1, 2.35), (8.1, 4.15), color="accent", width=1.6)
    bear(a, 2.5, 6.6, 1.65)
    words(a, 2.8, 10.0, "polar bear")
    seal(a, 2.7, 1.75, 1.15)
    words(a, 2.6, 0.75, "seal")
    fox(a, 7.6, 4.55, 1.25)
    words(a, 7.7, 7.0, "arctic fox")
    egg(a, 8.0, 1.75, 0.62, 0.36, [(-0.5, 0.2, 0.06), (-0.2, -0.4, 0.05), (0.0, 0.45, 0.07), (0.25, -0.1, 0.05),
                                   (-0.35, 0.6, 0.04), (0.5, 0.2, 0.04), (-0.6, -0.3, 0.05), (-0.1, 0.05, 0.04)])
    words(a, 7.9, 0.75, "guillemot egg")
    a.caption = "the Arctic"
    lion(b, 2.6, 6.6, 1.6)
    words(b, 2.8, 10.0, "lion")
    zebra(b, 2.4, 1.35, 1.12)
    words(b, 2.6, 0.75, "zebra")
    hyaena(b, 7.5, 4.55, 1.2)
    words(b, 7.5, 7.4, "spotted hyaena")
    egg(b, 8.0, 1.75, 0.66, 0.5, [(-0.4, 0.1, 0.02), (-0.1, -0.4, 0.02), (0.1, 0.35, 0.02), (0.4, -0.1, 0.02),
                                  (-0.3, 0.55, 0.02), (0.0, 0.0, 0.02)], blunt=0.08)
    words(b, 7.9, 0.75, "ostrich egg")
    b.caption = "East Africa"
