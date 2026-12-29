"""A2, Chapter 15, fig:a2-15-organs (section 1). The organs of the two plans in a cut from front to back, front at the left. A school drawing."""

from _a2_15 import GREY, ROSE, SHADE, closed, lead, line, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.30
SOFT = tint("ink", 0.72)


def pipe(c, pts, color="accent", width=2.2):
    c.spline(pts, color=color, width=width, cap="round")


def shared(c, front, back, bladder):
    """The plain outline of the lower belly, the pubic bone, the bladder and the end of the gut."""
    c.spline(front, color="muted", width=1.1)
    c.spline(back, color="muted", width=1.1)
    gut = [(1.92, 2.42), (2.06, 2.10), (1.86, 1.78), (1.92, 1.40), (1.88, 1.10), (2.08, 0.80), (2.16, 0.55)]
    c.spline(gut, color="ink", width=13.5)
    c.spline(gut, color=SOFT, width=11.8)
    c.spline(gut, color="white", width=2.4)
    c.polygon(closed(bladder), fill=SOFT, color="ink", width=0.9)


@figure("a2-15-organs", size=(W, H), aspect="equal", panels=2, cols=2,
        alt="Two simple cuts through the lower belly from the side, both facing left. Panel a, the plan with testes: a testis in the scrotum, a duct that runs up from it and behind the bladder, "
            "a small gland, and the penis with one pipe. Panel b, the plan with ovaries: an ovary, a uterine tube that bends over it, the uterus above the bladder, and the vagina. "
            "In both, the bladder and the end of the gut are drawn in grey.")
def organs(a, b):
    for c in (a, b):
        c.view(0, 2.62, 0, 2.80)
    a.caption = "the plan with testes"
    b.caption = "the plan with ovaries"

    front = [(0.38, 2.46), (0.30, 2.05), (0.36, 1.62), (0.50, 1.28)]
    back = [(2.44, 2.46), (2.42, 2.02), (2.58, 1.50), (2.54, 0.95), (2.22, 0.52)]
    # the penis and the scrotum
    a.polygon(closed([(0.50, 1.28), (0.40, 1.08), (0.32, 0.80), (0.30, 0.52), (0.40, 0.42), (0.51, 0.52), (0.55, 0.80), (0.68, 1.00), (0.80, 1.12)]), fill="white", color="muted", width=1.1)
    a.polygon(closed([(0.66, 0.98), (0.58, 0.72), (0.60, 0.42), (0.80, 0.27), (1.02, 0.38), (1.08, 0.66), (1.02, 0.90)]), fill="white", color="muted", width=1.1)
    a.spline([(1.07, 0.74), (1.40, 0.62), (1.80, 0.56), (2.10, 0.50)], color="muted", width=1.1)
    shared(a, front, back, [(1.02, 1.36), (0.84, 1.52), (0.82, 1.76), (1.04, 1.90), (1.30, 1.82), (1.36, 1.58), (1.22, 1.38)])
    a.polygon(oval(0.70, 1.42, 0.09, 0.17, tilt=-25), fill="white", color="muted", width=0.9)
    pipe(a, [(1.12, 1.38), (1.14, 1.12), (0.98, 0.97), (0.72, 1.06), (0.50, 0.92), (0.42, 0.66), (0.40, 0.45)], width=1.8)
    a.polygon(oval(1.14, 1.24, 0.14, 0.12), fill=ROSE, color="ink", width=0.9)
    a.segment((1.13, 1.36), (1.14, 1.12), color="accent", width=1.8)
    a.polygon(closed([(1.24, 1.32), (1.38, 1.36), (1.48, 1.52), (1.56, 1.50), (1.50, 1.36), (1.40, 1.26), (1.26, 1.24)]), fill=ROSE, color="ink", width=0.8)
    pipe(a, [(0.96, 0.66), (0.92, 0.88), (0.64, 1.16), (0.56, 1.46), (0.68, 1.80), (1.00, 2.03), (1.36, 1.92), (1.45, 1.66), (1.34, 1.42), (1.20, 1.28)])
    a.polygon(oval(0.92, 0.60, 0.09, 0.17, tilt=-8), fill=ROSE, color="ink", width=0.8)
    a.polygon(oval(0.81, 0.55, 0.14, 0.20, tilt=-8), fill=SHADE, color="ink", width=1.0)
    say(a, 0.62, 2.64, "ductus deferens")
    lead(a, (0.68, 2.54), (0.80, 1.95))
    say(a, 1.58, 2.64, "bladder")
    lead(a, (1.50, 2.54), (1.14, 1.74))
    say(a, 1.52, 0.10, "testis")
    lead(a, (1.21, 0.14), (0.84, 0.47))
    say(a, 0.30, 0.10, "penis")
    lead(a, (0.31, 0.21), (0.36, 0.42))
    say(a, 1.47, 0.84, "prostate")
    lead(a, (1.40, 0.95), (1.21, 1.18))
    say(a, 2.18, 0.26, "end of the gut")
    lead(a, (2.15, 0.37), (2.13, 0.60))

    front = [(0.38, 2.46), (0.30, 2.05), (0.36, 1.62), (0.52, 1.24), (0.76, 0.86), (0.94, 0.62)]
    b.spline([(0.94, 0.62), (0.98, 0.50), (1.10, 0.54), (1.24, 0.50), (1.32, 0.60)], color="muted", width=1.1)
    b.spline([(1.32, 0.60), (1.60, 0.58), (1.85, 0.56), (2.10, 0.50)], color="muted", width=1.1)
    shared(b, front, back, [(0.92, 1.10), (0.74, 1.20), (0.72, 1.36), (0.90, 1.46), (1.16, 1.42), (1.24, 1.26), (1.10, 1.12)])
    b.polygon(oval(0.68, 1.02, 0.08, 0.15, tilt=-35), fill="white", color="muted", width=0.9)
    pipe(b, [(1.00, 1.12), (1.03, 0.85), (1.08, 0.57)], color=GREY, width=2.2)
    pipe(b, [(1.52, 1.24), (1.42, 0.95), (1.27, 0.58)], color="ink", width=6.4)
    pipe(b, [(1.52, 1.24), (1.42, 0.95), (1.27, 0.58)], color=ROSE, width=4.8)
    b.polygon(closed([(1.60, 1.16), (1.46, 1.16), (1.38, 1.38), (1.16, 1.52), (0.88, 1.56), (0.70, 1.70), (0.74, 1.92), (0.98, 2.02), (1.26, 1.94), (1.50, 1.72), (1.62, 1.42)]), fill=SHADE, color="ink", width=1.1)
    line(b, (0.96, 1.73), (1.20, 1.68), (1.42, 1.50), (1.53, 1.26), color="accent", width=1.5)
    pipe(b, [(1.02, 2.00), (1.14, 2.22), (1.42, 2.30), (1.62, 2.18), (1.66, 2.02)], width=2.6)
    for d in (-0.10, -0.035, 0.03, 0.09):
        b.spline([(1.66, 2.04), (1.65 + d, 1.90)], color="accent", width=1.1, cap="round")
    b.polygon(oval(1.42, 2.02, 0.16, 0.105, tilt=10), fill=ROSE, color="ink", width=1.0)
    say(b, 0.78, 2.64, "uterine tube")
    lead(b, (0.98, 2.54), (1.22, 2.29))
    say(b, 1.72, 2.64, "ovary")
    lead(b, (1.67, 2.54), (1.45, 2.05))
    say(b, 1.03, 1.86, "uterus")
    say(b, 0.42, 0.40, "bladder")
    lead(b, (0.60, 0.50), (0.96, 1.22))
    say(b, 1.16, 0.26, "vagina")
    lead(b, (1.20, 0.36), (1.35, 0.76))
    say(b, 2.12, 0.26, "end of the gut")
    lead(b, (2.12, 0.37), (2.13, 0.60))
