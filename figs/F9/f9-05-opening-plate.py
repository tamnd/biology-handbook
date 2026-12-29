"""F9, Chapter 5, fig:f9-05-opening-plate. John Edmonstone at his bench, a reconstruction (Patchett et al. 2026)."""

from _f9_05 import CODE, DARK, MID, PALE, SOFT, Pen, falcon, w, words  # noqa: F401
from bhb.figlib import figure, tint


def skin(c, x, y, s):
    """A dried bird skin on its back, legs crossed and tied, with a label."""
    p = Pen(c, x, y, s)
    p.poly([(-1.0, 0.02), (-1.95, 0.12), (-1.95, -0.16), (-1.0, -0.18)], fill=MID)
    p.shape([(-1.2, -0.12), (-0.9, 0.18), (-0.2, 0.34), (0.45, 0.28), (0.8, 0.2), (1.1, 0.24), (1.3, 0.08),
             (1.22, -0.12), (0.9, -0.18), (0.2, -0.26), (-0.7, -0.26)], fill="white")
    p.shape([(0.4, 0.0), (0.0, 0.12), (-0.8, 0.0), (-1.4, -0.14), (-0.6, -0.24), (0.25, -0.2)], fill=SOFT)
    p.poly([(1.28, 0.12), (1.72, 0.02), (1.27, -0.04)], fill=MID)
    p.dot((1.1, 0.07), 0.05, fill="white")
    p.line((-0.75, 0.2), (-1.15, 0.5), width=1.2)
    p.line((-0.55, 0.25), (-1.05, 0.62), width=1.2)
    p.curve([(-1.0, 0.45), (-1.2, 0.8), (-1.45, 0.72)], width=0.7)
    p.poly([(-2.35, 0.95), (-1.45, 0.88), (-1.42, 0.56), (-2.32, 0.63)], fill="white", width=0.8)
    p.line((-2.2, 0.83), (-1.6, 0.78), color="muted", width=0.6)
    p.line((-2.2, 0.73), (-1.75, 0.69), color="muted", width=0.6)


def reel(c, x, y):
    """A reel of thread that lies on its side, with a loose end."""
    p = Pen(c, x, y, 1.0)
    p.curve([(0.1, -0.12), (0.45, -0.17), (0.65, 0.0), (0.95, 0.08), (1.15, -0.08)], width=0.7)
    p.poly([(-0.2, -0.13), (0.2, -0.13), (0.2, 0.13), (-0.2, 0.13)], fill=SOFT, width=0.7)
    for k in (-0.1, 0.0, 0.1):
        p.line((k, -0.13), (k, 0.13), width=0.5)
    for f in (-1, 1):
        p.poly([(f * 0.2, -0.19), (f * 0.28, -0.19), (f * 0.28, 0.19), (f * 0.2, 0.19)], width=0.7)


def knife(c, x, y):
    """A small knife with a wooden handle."""
    p = Pen(c, x, y, 1.0)
    p.poly([(0.0, 0.07), (0.62, 0.07), (0.82, -0.02), (0.6, -0.08), (0.0, -0.05)], width=0.8)
    p.poly([(-0.75, 0.09), (0.02, 0.08), (0.02, -0.07), (-0.75, -0.08)], fill=DARK, width=0.8)


def haddock(c, x, y, s):
    """A haddock from the side, facing left: three fins on the back, a dark line and a dark spot."""
    p = Pen(c, x, y, s)
    for q in ([(-0.55, 0.26), (-0.4, 0.62), (-0.1, 0.3)], [(0.0, 0.28), (0.12, 0.46), (0.48, 0.2)],
              [(0.54, 0.18), (0.62, 0.34), (0.92, 0.1)], [(-0.05, -0.24), (0.1, -0.42), (0.44, -0.18)],
              [(0.5, -0.16), (0.58, -0.32), (0.9, -0.08)], [(1.0, 0.07), (1.36, 0.3), (1.26, 0.0), (1.36, -0.28),
                                                              (1.0, -0.06)]):
        p.poly(q, fill=SOFT, width=0.7)
    p.shape([(-1.2, -0.02), (-1.0, 0.16), (-0.6, 0.28), (0.0, 0.29), (0.6, 0.17), (1.04, 0.06), (1.04, -0.05),
             (0.5, -0.16), (-0.1, -0.25), (-0.7, -0.24), (-1.08, -0.14)], fill="white")
    p.curve([(-0.72, 0.14), (-0.2, 0.12), (0.3, 0.03), (1.0, 0.01)], width=1.2)
    p.curve([(-0.74, 0.22), (-0.66, 0.02), (-0.76, -0.2)], width=0.7)
    p.oval((-0.47, 0.03), 0.12, 0.07, fill=DARK, width=0.4)
    p.dot((-0.98, 0.05), 0.06, fill="white", width=0.8)
    p.line((-1.19, -0.04), (-1.04, -0.06), width=0.7)


def book(c, x, y, s):
    """An open book, seen a little from above."""
    p = Pen(c, x, y, s)
    p.poly([(-1.05, -0.32), (0, -0.4), (1.05, -0.32), (0.85, 0.36), (0, 0.28), (-0.85, 0.36)], fill=MID)
    p.shape([(0, -0.3), (-0.4, -0.2), (-0.98, -0.26), (-0.8, 0.38), (-0.35, 0.42), (0, 0.32)], width=0.8)
    p.shape([(0, -0.3), (0.4, -0.2), (0.98, -0.26), (0.8, 0.38), (0.35, 0.42), (0, 0.32)], width=0.8)
    for k in range(4):
        y1 = 0.24 - 0.12 * k
        p.line((-0.7 - 0.03 * k, y1), (-0.14, y1 - 0.03), color="muted", width=0.6)
        if k < 2:
            p.line((0.14, y1 - 0.03), (0.7 + 0.03 * k, y1), color="muted", width=0.6)


def craftsman(c, x, y):
    """A man of about 1820 from behind: shirt, waistcoat, the strings of an apron. No features."""
    p = Pen(c, x, y, 1.0)
    brown = tint("ink", 0.22)
    for f in (-1, 1):
        p.poly([(f * 0.05, 3.7), (f * 0.95, 3.7), (f * 0.9, 2.2), (f * 0.72, 0.3), (f * 0.2, 0.3), (f * 0.12, 2.0)],
               fill=MID)
        p.shape([(f * 0.16, 0.3), (f * 0.14, 0.06), (f * 0.45, 0.0), (f * 0.86, 0.02), (f * 0.86, 0.22),
                 (f * 0.72, 0.34)], fill="ink")
    for f in (-1, 1):
        p.shape([(f * 1.95, 4.32), (f * 2.12, 4.42), (f * 2.38, 4.36), (f * 2.42, 4.2), (f * 2.2, 4.1),
                 (f * 1.95, 4.12)], fill=brown)
        p.shape([(f * 0.72, 6.2), (f * 1.2, 5.98), (f * 1.52, 5.4), (f * 1.86, 4.72), (f * 2.08, 4.38),
                 (f * 2.02, 4.08), (f * 1.62, 4.1), (f * 1.3, 4.6), (f * 0.95, 5.2), (f * 0.7, 5.6)])
        p.curve([(f * 1.62, 4.82), (f * 1.45, 4.72), (f * 1.36, 4.52)], width=0.6)
        p.curve([(f * 1.94, 4.4), (f * 1.88, 4.24), (f * 1.9, 4.08)], width=0.8)
    p.shape([(-0.26, 6.9), (-0.28, 6.45), (-0.3, 6.25), (0.3, 6.25), (0.28, 6.45), (0.26, 6.9)], fill=brown)
    p.shape([(-0.42, 6.42), (0.0, 6.52), (0.42, 6.42), (0.46, 6.2), (0.0, 6.12), (-0.46, 6.2)])
    p.poly([(-0.44, 6.28), (0.0, 6.2), (0.44, 6.28), (0.9, 6.08), (0.98, 5.4), (0.86, 4.6), (0.98, 3.55),
            (-0.98, 3.55), (-0.86, 4.6), (-0.98, 5.4), (-0.9, 6.08)], fill=SOFT)
    p.line((0, 6.18), (0, 3.55), width=0.6)
    p.poly([(-0.87, 4.72), (0.87, 4.72), (0.88, 4.5), (-0.88, 4.5)], fill="white", width=0.7)
    p.shape([(0, 4.62), (-0.34, 4.82), (-0.42, 4.6), (-0.3, 4.44)], width=0.7)
    p.shape([(0, 4.62), (0.34, 4.82), (0.42, 4.6), (0.3, 4.44)], width=0.7)
    p.curve([(0, 4.6), (-0.12, 4.2), (-0.2, 3.8)], width=0.9)
    p.curve([(0, 4.6), (0.14, 4.25), (0.16, 3.85)], width=0.9)
    for f in (-1, 1):
        p.oval((f * 0.52, 7.12), 0.1, 0.17, fill=brown)
    p.shape([(-0.3, 6.72), (-0.5, 7.0), (-0.54, 7.35), (-0.4, 7.72), (0.0, 7.88), (0.4, 7.72), (0.54, 7.35),
             (0.5, 7.0), (0.3, 6.72), (0.0, 6.66)], fill="ink")


@figure("f9-05-opening-plate", size=(w(1), 3.2), aspect="equal",
        alt="A drawing of a man seen from behind at a long workbench. He has no features. In front of him stands a"
            " falcon on a wooden block. To the left lie a dried bird skin with a label, thread and a small knife. To the"
            " right lie a haddock and an open book. The words below say: John Edmonstone at work, Edinburgh, 1822.")
def plate(c):
    c.view(0, 15.87, 0.1, 9.6)
    c.segment((0.3, 1.75), (15.57, 1.75), color="muted", width=0.8)
    for x in (1.0, 14.3):
        c.polygon([(x, 1.35), (x + 0.5, 1.35), (x + 0.5, 4.9), (x, 4.9)], fill=PALE, color="ink", width=0.9)
    c.polygon([(1.5, 2.5), (14.3, 2.5), (14.3, 2.8), (1.5, 2.8)], fill="white", color="ink", width=0.7)
    c.polygon([(0.4, 4.95), (15.47, 4.95), (14.95, 6.2), (0.92, 6.2)], fill="white", color="ink", width=1.0)
    c.polygon([(0.4, 4.6), (15.47, 4.6), (15.47, 4.95), (0.4, 4.95)], fill=PALE, color="ink", width=1.0)
    skin(c, 3.0, 5.83, 0.8)
    c.polygon([(8.65, 5.55), (10.35, 5.55), (10.35, 6.15), (8.65, 6.15)], fill=SOFT, color="ink", width=0.9)
    c.polygon([(8.65, 6.15), (10.35, 6.15), (10.2, 6.4), (8.8, 6.4)], fill="white", color="ink", width=0.9)
    falcon(c, 9.45, 6.3, 1.0, flip=-1)
    haddock(c, 12.0, 5.5, 0.82)
    book(c, 14.05, 5.62, 0.72)
    reel(c, 1.75, 5.22)
    knife(c, 3.5, 5.24)
    craftsman(c, 7.0, 1.3)
    words(c, 7.93, 0.55, ["John Edmonstone at work, Edinburgh, 1822"], 0.5, color="ink")
