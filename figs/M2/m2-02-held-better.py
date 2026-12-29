"""M2, Chapter 2, fig:m2-02-held-better (section 2). Three drawings of the phosphate ion, and the ion in its coat of water."""

from _m2_02 import Mol, inch, math, minus, say, tint, w, water
from bhb.figlib import figure

W, H = w(1), 2.2
ARMS = {"A": 180, "B": -90, "D": 0}


@figure("m2-02-held-better", size=(W, H), aspect="equal",
        alt="Left, three drawings of the phosphate ion with double-headed arrows between them. In each the double bond goes to another oxygen, and the two negative charges "
            "sit on the other two. Right, the real ion: three oxygens share the charge as equal partners, one oxygen carries a hydrogen, and water molecules stand round "
            "the ion with their hydrogens toward the oxygens.")
def held(c):
    c.view(0, W, 0, H)
    inch(c)
    y, b = 1.18, 0.25
    for k, double in enumerate("ABD"):
        x = 0.46 + 1.12 * k
        spec = "P 0,0; OH:OH P 90" + "".join(f"; O{n}:O P {a}{' =' if n == double else ''}" for n, a in ARMS.items())
        m = Mol(c, (x, y), spec, b=b)
        for n, a in ARMS.items():
            if n != double:
                d = math.radians(a)
                minus(c, m[f"O{n}"] + (0.15 * math.cos(d), 0.15 * math.sin(d)), r=0.056)
        if k < 2:
            c.arrow((x + 0.46, y + 0.33), (x + 0.66, y + 0.33), color="ink", width=1.0, both=True)
    say(c, 1.58, 0.14, "three drawings")
    c.path([(3.30, 0.1), (3.30, H - 0.1)], color="light", width=0.8)
    # the ion itself
    at = (4.30, 1.18)
    r, far = 0.17, 0.27
    for a in (180, -90, 0, 90):
        d = math.radians(a)
        p = (at[0] + far * math.cos(d), at[1] + far * math.sin(d))
        if a == 90:
            c.circle((p[0] + 0.15, p[1] + 0.10), 0.085, fill="white", color="ink", width=0.8)
        c.circle(p, r, fill="white" if a == 90 else tint("accent", 0.55), color="ink", width=0.9)
        c.label(p, r"\mathrm{O}", pos="center")
    c.circle(at, 0.15, fill=tint("ink", 0.62), color="ink", width=0.9)
    c.label(at, r"\mathrm{P}", pos="center")
    for a, q in ((180, 0.66), (152, 0.60), (208, 0.60), (-62, 0.67), (-118, 0.67), (0, 0.66), (28, 0.62), (-28, 0.60)):
        d = math.radians(a)
        p = (at[0] + q * math.cos(d), at[1] + q * math.sin(d))
        near = min(((at[0] + far * math.cos(math.radians(t)), at[1] + far * math.sin(math.radians(t))) for t in (180, -90, 0)),
                   key=lambda s: math.dist(s, p))
        water(c, p, math.degrees(math.atan2(near[1] - p[1], near[0] - p[0])) + 52, s=0.85)
    say(c, 4.30, 0.14, "the ion in water")
