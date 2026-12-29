"""M1, Chapter 8, fig:m1-08-muscle (section 5). Oxygen from a small vessel into a working fibre, and the two places on the curve."""

from _m1_08 import Plot, inch, ligand, one_pocket, protein, say
from bhb.figlib import figure, tint

W, H = 5.29, 2.75
P50 = 3.2
VESSEL = [(0.16, 0.42), (0.36, 0.55), (0.18, 0.70), (0.40, 0.83), (0.17, 0.98), (0.35, 1.10), (0.16, 1.25), (0.38, 1.38), (0.19, 1.52),
          (0.37, 1.67), (0.17, 1.81), (0.38, 1.95), (0.18, 2.09)]
FIBRE = [(0.95, 0.56), (1.42, 0.50), (1.90, 0.60), (1.10, 1.00), (1.62, 0.98), (0.92, 1.44), (1.38, 1.42), (1.88, 1.40), (1.14, 1.86), (1.66, 1.84)]
FULL = {0, 3, 5, 6, 9}


@figure("m1-08-muscle", size=(W, H),
        alt="Left, a small blood vessel beside a muscle fibre. Oxygen dots are crowded in the vessel and few in the fibre, where round myoglobins with a notch are "
            "about half full. Right, the binding curve from 0 to 45 mmHg. A dot at 3.1 is marked working fibre, 0.49, and a dot at 38 blood vessel, 0.92.")
def muscle(c):
    inch(c, W, H)
    c.path([(0.05, 0.30), (0.52, 0.30), (0.52, 2.22), (0.05, 2.22)], closed=True, fill=tint("energy", 0.82), color=None)
    for x in (0.05, 0.52):
        c.segment((x, 0.30), (x, 2.22), color="energy", width=1.4)
    c.rounded_rect(0.68, 0.30, 2.14, 2.22, 0.07, fill=tint("membrane", 0.88), color="membrane", width=1.2)
    for p in VESSEL:
        ligand(c, *p, 0.040)
    for k, (x, y) in enumerate(FIBRE):
        protein(c, x, y, 0.125, full=k in FULL)
    for p in ((1.18, 0.74), (0.80, 1.17), (1.86, 1.12)):
        ligand(c, *p, 0.040)
    for y in (0.76, 1.24, 1.68):
        c.arrow((0.44, y), (0.77, y), color="accent", width=1.5)
    say(c, 0.29, 2.40, "blood")
    say(c, 1.41, 2.40, "muscle fibre")
    f = Plot(c, (2.80, 0.56, 5.08, 2.22), (0, 45), (0, 1))
    c.path([f(0, 1), f(45, 1)], color="light", width=0.8)
    f.axes([0, 10, 20, 30, 40], [0, 0.5, 1], "partial pressure of oxygen (mmHg)", "share of full pockets")
    f.curve(lambda x: one_pocket(x, P50), 0, 45)
    lo, hi = one_pocket(3.1, P50), one_pocket(38, P50)
    f.guide((3.1, 0), (3.1, lo))
    f.guide((38, 0), (38, hi))
    f.dot(3.1, lo, color="accent", r=2.8)
    f.dot(38, hi, color="accent", r=2.8)
    say(c, *f(4.8, 0.50), "working fibre", pos="right", gap=0)
    say(c, *f(4.8, 0.37), f"{lo:.2f} at 3.1", pos="right", gap=0)
    say(c, *f(36.8, 0.78), "blood vessel", pos="left", gap=0)
    say(c, *f(36.8, 0.65), f"{hi:.2f} at 38", pos="left", gap=0)
