"""G2, Chapter 4, fig:g2-04-fingerprint-a-and-s. The pieces of haemoglobin after the cut with trypsin: the net charge at pH
6.4 and the mean value of Kyte and Doolittle, both calculated from the sequence."""

from _g2_04 import ALPHA, BETA, CODE, HOT, charge, cut, inch, oil, say  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 4.5, 2.6
X0, X1, Y0, Y1 = -2.4, 2.4, -4.4, 1.8


def at(z, h):
    return ((z - X0) / (X1 - X0) * W, (h - Y0) / (Y1 - Y0) * H)


@figure(
    "g2-04-fingerprint-a-and-s",
    size=(5.3, 3.45),
    alt=(
        "A plot with the net charge from minus 2 to plus 2 across and the oily share upwards. Open circles are pieces of the alpha "
        "chain, filled grey circles pieces of the beta chain. One orange piece is drawn twice: in A at minus 0.45 and low, in S at "
        "plus 0.54 and higher, with a curved arrow from the first to the second."
    ))
def fingerprint(c):
    inch(c)
    c.rounded_rect(0, 0, W, H, 0.01, color="ink", width=0.9)
    c.segment(at(0, Y0), at(0, Y1), color="light", width=0.8, layer=BACK)
    for z in (-2, -1, 0, 1, 2):
        c.segment(at(z, Y0), (at(z, 0)[0], -0.05), width=0.8)
        c.text((at(z, 0)[0], -0.17), f"${z:+d}$" if z else "$0$")
    for h in (-4, -3, -2, -1, 0, 1):
        c.segment(at(X0, h), (-0.05, at(0, h)[1]), width=0.8)
        c.text((-0.09, at(0, h)[1]), f"${h}$", pos="left", gap=0)
    say(c, W / 2, -0.4, "net charge of the piece")
    say(c, -0.3, H + 0.17, "oily share (mean of the side chains)", pos="right")
    for p in cut(ALPHA):
        c.circle(at(charge(p), oil(p)), 0.055, fill="white", color="ink", width=1.0)
    for p in cut(BETA)[1:]:
        if p != "K":
            c.circle(at(charge(p), oil(p)), 0.05, fill="#8A919D", color="ink", width=0.8)
    a, s = (at(charge(p), oil(p)) for p in ("VHLTPEEK", "VHLTPVEK"))
    c.spline([(a[0] + 0.07, a[1] - 0.07), (a[0] + 0.42, a[1] - 0.12), (s[0] - 0.12, s[1] - 0.2), (s[0] - 0.03, s[1] - 0.09)], color=HOT, width=1.4, arrow="->")
    for p in (a, s):
        c.circle(p, 0.07, fill=HOT, color="white", width=0.8)
    say(c, a[0] - 0.02, a[1] - 0.21, "A: VHLTPEEK", pos="left", color=HOT)
    say(c, at(0.42, 0)[0], at(0, 0.36)[1], "S: VHLTPVEK", color=HOT)
    c.circle(at(-2.2, -3.45), 0.055, fill="white", color="ink", width=1.0)
    say(c, at(-2.2, 0)[0] + 0.12, at(0, -3.45)[1], "alpha chain", pos="right")
    c.circle(at(-2.2, -3.95), 0.05, fill="#8A919D", color="ink", width=0.8)
    say(c, at(-2.2, 0)[0] + 0.12, at(0, -3.95)[1], "beta chain", pos="right")
    u, v = at(charge("K"), oil("K"))
    say(c, u - 0.12, v, "one lysine, from both chains", pos="left")
