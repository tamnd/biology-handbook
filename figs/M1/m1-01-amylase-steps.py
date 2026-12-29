"""M1, Chapter 1, fig:m1-01-amylase-steps (section 5). One round of amylase in four steps."""

from _m1_01 import A, Inch, balls, math, np, rings, sugars, tint, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.55
PW, PH = 2.5, 1.40
S = 0.0050
AT = (1.62, 0.70)


def drop(c, x, y):
    """A drop of water, the sign for one molecule."""
    c.spline([(x, y + 0.085), (x + 0.045, y - 0.005), (x + 0.03, y - 0.05), (x, y - 0.062), (x - 0.03, y - 0.05), (x - 0.045, y - 0.005)], fill=tint("water", 0.35), color="water", width=0.9, closed=True)


@figure("m1-01-amylase-steps", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels with the same enzyme, a plum-coloured lump of small balls with a cleft across its front. Panel a: the cleft is empty, and a chain of eight blue sugar "
            "rings lies beside the enzyme. Panel b: the chain lies in the cleft, and a small triangle marks one bond between two rings. Panel c: the chain is cut at the "
            "triangle, and a drop of water stands at the gap. Panel d: two shorter chains have left the enzyme, and the cleft is empty again.")
def steps(a, b, d, e):
    site = rings()[:, :2] * A / S + AT
    chain = np.vstack([site[0] + (-0.115, 0.02), site, site[-1] + (0.11, 0.05)])
    free = np.array([(0.105 * k, 0.03 * math.sin(1.5 * k)) for k in range(8)])
    for c, words in ((a, "the cleft is empty"), (b, "a chain lies in it"), (d, "water comes, the bond breaks"), (e, "two pieces leave")):
        c.view(0, PW * S, 0, PH * S)
        balls(Inch(c, S), *AT, reach=2.9)
        c.caption = words
    kw = dict(r=0.05, width=1.7)
    sugars(Inch(a, S), free + (0.10, 1.18), **kw)
    sugars(Inch(b, S), chain, **kw)
    cut = (chain[4] + chain[5]) / 2
    Inch(b, S).polygon([cut + (0, 0.07), cut + (-0.055, 0.17), cut + (0.055, 0.17)], fill="series2", color="white", width=0.7)
    left, right = chain[:5] + (-0.035, 0), chain[5:] + (0.045, 0.01)
    sugars(Inch(d, S), left, **kw)
    sugars(Inch(d, S), right, **kw)
    drop(Inch(d, S), *(cut + (0.005, 0.15)))
    sugars(Inch(e, S), free[:5] + (0.12, 1.18), **kw)
    sugars(Inch(e, S), free[:3] + (2.16, 0.12), **kw)
