"""A2, Chapter 5, fig:a2-05-opening-plate (index.md). A person at a table lifts a cup, with the bones and two muscles of the arm shown. No picture was used."""

from _a2_05 import REST, WORK, Arm, lead, line, mug, oval, say, tube, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
TONE = tint("membrane", 0.62)      # skin
CLEAR = tint("membrane", 0.90)     # skin of the arm that is drawn as if it were clear
CLOTH = tint("muted", 0.62)
WOOD = tint("ink", 0.62)
ALT = ("A person sits at a table, seen from the side, and lifts a full cup with one hand. The skin of the raised arm is drawn as if it were clear. Inside it lie the "
       "bones and, on the front of the upper arm, a thick muscle that runs down to a bone of the forearm. A second muscle lies along the back of the upper arm. "
       "Labels name the two muscles.")


@figure("a2-05-opening-plate", size=(W, H), aspect="equal", alt=ALT)
def plate(c):
    c.view(-0.55, W - 0.55, 0, H)
    c.polygon([(-0.53, 0.02), (W - 0.57, 0.02), (W - 0.57, H - 0.02), (-0.53, H - 0.02)], fill=tint("muted", 0.92), color=None)
    # the chair
    c.rounded_rect(0.62, 0.02, 0.74, 1.75, 0.05, fill=WOOD, color="ink", width=0.9)
    # the trunk
    trunk = sh.spline([(0.80, 0.02), (0.74, 0.70), (0.76, 1.30), (0.92, 1.84), (1.22, 2.10), (1.52, 2.14), (1.80, 1.98), (1.98, 1.62), (2.06, 1.10), (2.06, 0.02)], 8)
    c.polygon(trunk, fill=CLOTH, color="ink", width=1.1)
    # neck and head, face to the right
    c.polygon(tube([(1.36, 1.98), (1.46, 2.22), (1.52, 2.42)], (0.62, 0.44, 0.50)), fill=TONE, color=None)
    line(c, (1.17, 2.09), (1.26, 2.20), (1.30, 2.40), width=1.1)
    line(c, (1.66, 2.10), (1.67, 2.18), (1.76, 2.27), width=1.1)
    face = sh.spline([(1.30, 2.40), (1.16, 2.68), (1.18, 3.02), (1.40, 3.26), (1.72, 3.28), (1.94, 3.10), (1.98, 2.92), (1.97, 2.84), (2.09, 2.68), (2.08, 2.64), (1.99, 2.61),
                      (2.03, 2.54), (2.00, 2.50), (2.02, 2.45), (1.98, 2.41), (1.98, 2.32), (1.88, 2.25), (1.74, 2.27), (1.60, 2.36)], 8, closed=True)
    c.polygon(face, fill=TONE, color="ink", width=1.1)
    hair = sh.spline([(1.31, 2.40), (1.12, 2.60), (1.09, 2.96), (1.28, 3.28), (1.62, 3.40), (1.90, 3.28), (1.99, 3.06), (1.84, 3.10), (1.70, 3.02), (1.66, 2.86), (1.60, 2.80), (1.52, 2.62), (1.44, 2.48)], 8, closed=True)
    c.polygon(hair, fill="ink", color=None)
    c.polygon(oval(1.60, 2.70, 0.055, 0.085), fill=TONE, color="ink", width=0.9)
    c.circle((1.88, 2.82), 0.022, fill="ink", color=None)
    line(c, (1.82, 2.93), (1.88, 2.95), (1.93, 2.93), width=1.2)
    line(c, (2.00, 2.50), (1.95, 2.50), (1.91, 2.52), width=0.9)
    # the table
    c.polygon([(2.46, 0.50), (W - 0.57, 0.50), (W - 0.57, 0.62), (2.46, 0.62)], fill=WOOD, color="ink", width=0.9)
    c.polygon([(4.36, 0.02), (4.48, 0.02), (4.48, 0.50), (4.36, 0.50)], fill=WOOD, color="ink", width=0.9)
    c.polygon([(3.30, 0.64), (4.04, 0.64), (3.94, 0.70), (3.40, 0.70)], fill="white", color="ink", width=0.9)
    # the arm
    s = 1 / 212
    a = Arm(c, (1.90, 0.74), s, up=116, fore=33)
    a.skin([a.fist()], upper=285, wide=(118, 126, 128, 106, 80), fill=CLEAR, width=1.2)
    a.bones()
    a.triceps(32, REST, bow=8)
    a.biceps(56, WORK, ends=0.19, bow=18)
    # the sleeve, short and at the shoulder
    c.polygon(sh.spline([a.u(236, -70), a.u(240, 0), a.u(236, 70), a.u(290, 70), a.u(335, 30), a.u(335, -30), a.u(300, -70)], 8, closed=True), fill=CLOTH, color="ink", width=1.1)
    # the cup, held by its handle
    x, y = a.f(322, 26)
    x += 0.24
    mug(c, x, y + 0.06, 0.40, 0.44, handle=-1, drink=tint("accent", 0.30))
    a.fingers()
    for d in (-0.08, 0.06):
        line(c, (x + d, y + 0.36), (x + d + 0.05, y + 0.46), (x + d - 0.02, y + 0.56), (x + d + 0.03, y + 0.66), color="muted", width=1.0)
    say(c, 2.52, 2.74, "muscle on the front: it pulls", pos="right")
    lead(c, (2.50, 2.70), a.u(150, 40))
    say(c, 0.64, 0.98, "muscle on the back", pos="left")
    lead(c, (0.66, 0.98), a.u(120, -34))
