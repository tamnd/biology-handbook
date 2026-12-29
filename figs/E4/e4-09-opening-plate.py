"""E4, Chapter 9, fig:e4-09-opening-plate. The wet ground at Rhynie, with four of its plants at one scale.

Heights and widths of the stalks after the University of Aberdeen pages on the Rhynie chert and Kerp (2018):
Aglaophyton about 15 cm high, stalks to 6 mm; Rhynia to 20 cm, 3 mm; Asteroxylon about 40 cm, 12 mm, flaps to 5 mm;
Horneophyton to 20 cm, 2 mm. Redrawn in outline after those descriptions. 1 inch of the plants is 21 cm.
The pool, the steam and the colours are restored."""
import math
import random

from _e4_09 import GREEN, Stems, ell, smooth, w

from bhb.figlib import figure, tint

W, H = w(1), 3.1
CM = 1 / 21


def twin(c, s):
    def tip(p, a):
        for d in (16, -16):
            t = math.radians(a + d)
            ell(c, (p[0] + 0.55 * s * math.cos(t), p[1] + 0.55 * s * math.sin(t)), s * 0.6, s * 0.24, a + d,
                fill=tint("rna", 0.45), color="rna", width=0.6)
    return tip


def single(c, s):
    def tip(p, a):
        t = math.radians(a)
        ell(c, (p[0] + 0.5 * s * math.cos(t), p[1] + 0.5 * s * math.sin(t)), s * 0.6, s * 0.36, a,
            fill=tint("rna", 0.45), color="rna", width=0.6)
    return tip


def asteroxylon(c, x, y, h, rng):
    st = Stems(c, width=0.6)

    def shoot(pts, w0, w1, flap):
        ln = st.add(pts, w0, w1)
        for i in range(2, len(ln), 1):
            (x0, y0), (x1, y1) = ln[i - 1], ln[i]
            d = math.hypot(x1 - x0, y1 - y0)
            nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            half = (w0 + (w1 - w0) * i / len(ln)) / 2
            for s in (1, -1):
                q = (x1 + s * nx * half, y1 + s * ny * half)
                c.segment(q, (q[0] + s * nx * flap + (x1 - x0) / d * flap * 0.8, q[1] + s * ny * flap + (y1 - y0) / d * flap * 0.8),
                          color=GREEN, width=0.6)
    wd = 1.2 * CM
    shoot([(x + 0.02, y + 0.30 * h), (x + 0.17, y + 0.48 * h), (x + 0.24, y + 0.72 * h)], wd * 0.6, wd * 0.4, 0.4 * CM)
    shoot([(x + 0.00, y + 0.42 * h), (x - 0.15, y + 0.58 * h), (x - 0.20, y + 0.80 * h)], wd * 0.6, wd * 0.4, 0.4 * CM)
    shoot([(x - 0.03, y), (x + 0.02, y + 0.35 * h), (x - 0.01, y + 0.7 * h), (x + 0.05, y + h)], wd, wd * 0.5, 0.5 * CM)
    st.draw()


@figure("e4-09-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing of wet ground beside a warm pool with steam. Low plants without leaves stand at the edge of the water. "
            "From left to right they are Horneophyton with forked stalks, Aglaophyton with thicker stalks and pairs of spore "
            "cases, Asteroxylon, twice as high and covered with small flaps, and Rhynia with thin forked stalks. A bar shows 10 "
            "centimetres, a quarter of the height of Asteroxylon. Behind them lies a low bare slope.")
def plate(c):
    c.view(0, W, 0, H)
    rng = random.Random(7)
    c.polygon([(0, 1.62), *smooth([(0.0, 1.70), (1.2, 1.82), (2.6, 1.98), (3.9, 2.16), (W, 2.24)]), (W, 1.2), (0, 1.2)],
              fill=tint("muted", 0.86), color=None, width=0)
    c.path(smooth([(0.0, 1.70), (1.2, 1.82), (2.6, 1.98), (3.9, 2.16), (W, 2.24)]), color="muted", width=0.7)
    for k, (x0, y0) in enumerate(((3.50, 2.16), (3.74, 2.19), (4.62, 2.27))):
        c.path(smooth([(x0, y0), (x0 + 0.08, y0 + 0.16), (x0 - 0.05, y0 + 0.32), (x0 + 0.07, y0 + 0.50), (x0 - 0.01, y0 + 0.66)]),
               color="light", width=3.0)
    c.polygon([(0, 1.36), *smooth([(0, 1.36), (1.0, 1.40), (2.3, 1.50), (3.7, 1.46), (W, 1.56)]), (W, 0), (0, 0)],
              fill=tint("wall", 0.72), color=None, width=0)
    pool = smooth([(0.0, 0.52), (0.8, 0.66), (1.9, 0.58), (3.0, 0.70), (4.2, 0.60), (W, 0.74)])
    c.polygon([(0, 0), *pool, (W, 0)], fill=tint("water", 0.72), color=None, width=0)
    c.path(pool, color="water", width=0.9)
    for k in range(13):
        x, y = rng.uniform(0.1, W - 0.5), rng.uniform(0.36, 0.50)
        c.segment((x, y), (x + rng.uniform(0.15, 0.3), y), color="water", width=0.5)
    for x, a in ((0.42, 93), (0.60, 84), (0.80, 98), (0.95, 88)):
        st = Stems(c, width=0.5)
        st.fork(x, 0.78 + rng.uniform(-0.03, 0.05), a, 0.42, 0.2 * CM, 2, 20, rng, single(c, 0.6 * CM), shrink=0.62)
        st.draw()
    for x, a, y in ((1.62, 94, 0.80), (1.80, 86, 0.72), (2.02, 97, 0.78), (2.16, 83, 0.71)):
        st = Stems(c, width=0.5)
        st.fork(x, y, a, 0.36, 0.6 * CM, 1, 22, rng, twin(c, 1.2 * CM), shrink=0.75)
        st.draw()
    asteroxylon(c, 3.02, 0.80, 40 * CM, rng)
    for x, a in ((3.92, 95), (4.06, 88), (4.24, 97), (4.40, 85), (4.58, 92)):
        st = Stems(c, width=0.5)
        st.fork(x, 0.80 + rng.uniform(-0.04, 0.04), a, 0.42, 0.3 * CM, 2, 17, rng, single(c, 0.36 * CM), shrink=0.60)
        st.draw()
    for x, words in ((0.68, "Horneophyton"), (1.90, "Aglaophyton"), (3.02, "Asteroxylon"), (4.24, "Rhynia")):
        c.text((x, 0.23), r"\textit{" + words + "}", pos="center")

    c.segment((4.97, 0.84), (4.97, 0.84 + 10 * CM), color="ink", width=1.6)
    c.text((4.97, 0.84 + 10 * CM), "10 cm", pos="above")
