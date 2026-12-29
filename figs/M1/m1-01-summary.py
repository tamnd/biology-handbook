"""M1, Chapter 1, fig:m1-01-summary. The chapter on one page: one chain, one size, shape and job, many copies."""

from _m1_01 import COLOUR, KIND, Inch, head, math, np, oval, say, sugars, tint, w
from bhb.figlib import figure

W, H = w(1), 3.5
MW, MH = W / 2, H / 2


def one_chain(p, x, y):
    seq = "VHLTPEEKSAV"
    q = [(x - 1.0 + 0.2 * k, y + 0.12 * math.sin(0.75 * k)) for k in range(len(seq))]
    p.path(q, color="ink", width=1.0)
    for a, at in zip(seq, q, strict=True):
        p.circle(at, 0.088, fill=COLOUR[KIND[a]], color="ink", width=0.6)
        p.text(at, r"\textbf{" + a + "}")
    say(p, x - 1.19, y, "N")
    say(p, x + 1.19, y + 0.10, "C")


@figure("m1-01-summary", size=(W, H), aspect="equal",
        alt="Four panels. One chain: a string of coloured beads with letters, from the N end to the C end. One mass and one size: a ball of 100 "
            "residues, 2.9 nanometres wide, beside a ball of 800 residues, 5.9 nanometres wide. The shape does the job: a rod, a lump with four pockets, and a lump with a cleft that holds a chain of sugar "
            "rings. Many copies: a scale from 1 to one thousand million with marks for a gene switch, a frame protein and haemoglobin in a red cell.")
def summary(c):
    c.view(0, W, 0, H)
    p = Inch(c, 1.0)
    p.path([(MW, 0.05), (MW, H - 0.05)], color="light", width=0.7)
    p.path([(0.05, MH), (W - 0.05, MH)], color="light", width=0.7)
    for x, y, words in ((MW / 2, H - 0.16, "One chain"), (1.5 * MW, H - 0.16, "One mass and one size"), (MW / 2, MH - 0.16, "The shape does the job"), (1.5 * MW, MH - 0.16, "Many copies")):
        head(p, x, y, words)
    one_chain(p, MW / 2, 1.5 * MH + 0.02)
    say(p, MW / 2, 1.5 * MH - 0.50, "twenty kinds of residue")

    x, y = 1.5 * MW, 1.5 * MH + 0.02
    for u, r in ((-0.62, 0.23), (0.52, 0.46)):
        p.circle((x + u, y + 0.04), r, fill=tint("protein", 0.55), color="protein", width=1.0)
        p.path([(x + u - r, y - 0.48), (x + u + r, y - 0.48)], color="ink", width=1.0)
        for v in (-r, r):
            p.path([(x + u + v, y - 0.52), (x + u + v, y - 0.44)], color="ink", width=1.0)
    say(p, x - 0.62, y - 0.64, "100~residues")
    say(p, x + 0.52, y - 0.64, "800~residues")
    say(p, x - 0.62, y + 0.04, "2.9~nm")
    say(p, x + 0.52, y + 0.04, "5.9~nm")

    y = 0.5 * MH + 0.05
    x = 0.42
    for d in (-0.045, 0.045):
        q = [(x + d * math.cos(6 * t) * 1.3, y - 0.42 + 0.84 * t) for t in np.linspace(0, 1, 40)]
        p.path(q, color="protein", width=3.4)
    x = 1.17
    for u, v in ((-0.15, -0.14), (0.15, -0.14), (-0.15, 0.14), (0.15, 0.14)):
        p.polygon(oval(x + u, y + v, 0.19), fill=tint("protein", 0.6), color="protein", width=0.9)
    for u, v in ((-0.17, -0.16), (0.17, -0.16), (-0.17, 0.16), (0.17, 0.16)):
        p.circle((x + u, y + v), 0.05, fill="white", color="protein", width=0.9)
    x = 2.10
    t = np.radians(np.linspace(125, 415, 40))
    q = [(x + 0.38 * math.cos(a), y - 0.05 + 0.32 * math.sin(a)) for a in t]
    p.spline([*q, (x + 0.12, y + 0.05), (x - 0.12, y + 0.05)], fill=tint("protein", 0.55), color="protein", width=1.0, closed=True)
    sugars(p, [(x - 0.42 + 0.12 * k, y + 0.24 - (0.09 if k in (3, 4) else 0.05 if k in (2, 5) else 0)) for k in range(8)], r=0.055, width=1.3)
    for x, words in ((0.42, "hold"), (1.17, "carry"), (2.10, "cut")):
        say(p, x, 0.20, words)

    x0, x1, y = MW + 0.22, W - 0.22, 0.62

    def u(e):
        return x0 + (x1 - x0) * e / 9

    p.path([(x0, y), (x1, y)], color="ink", width=1.0)
    for e in range(10):
        p.path([(u(e), y), (u(e), y - 0.05)], color="ink", width=0.8)
        if e % 3 == 0:
            say(p, u(e), y - 0.17, f"$10^{{{e}}}$" if e else "1")
    say(p, (x0 + x1) / 2, 0.20, "copies in one cell")
    for e, v, words, pos in ((1.5, 0.24, "gene switch", "center"), (6.0, 0.24, "frame protein", "center"), (8.49, 0.50, "haemoglobin in a red cell", "left")):
        p.path([(u(e), y), (u(e), y + v - 0.08)], color="protein", width=0.9)
        c.point((u(e), y), color="protein", r=2.8)
        say(p, u(e) + (0.22 if pos == "left" else 0), y + v, words, pos=pos)
