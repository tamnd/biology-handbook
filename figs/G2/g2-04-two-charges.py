"""G2, Chapter 4, fig:g2-04-two-charges. The net charge of two haemoglobins near pH 7 (zeros of Pauling and others, 1949),
and three lanes in a field at pH 6.9."""

from _g2_04 import CODE, DNA, HOT, PALE, head, inch, say, tint  # noqa: F401
from bhb.figlib import BACK, figure

W, H = 2.25, 2.4
P0, P1, SLOPE = 6.6, 7.4, 9.1
AZ, SZ = 6.87, 7.09
RED = "#9B3A2E"


@figure(
    "g2-04-two-charges",
    size=(5.3, 3.3),
    alt=(
        "Panel a: net charge against pH from 6.6 to 7.4. Two parallel lines fall to the right; A crosses zero at 6.87 and S at "
        "7.09, with a grey band between. Panel b: three lanes at pH 6.9 between a minus pole at the top and a plus pole at the "
        "bottom. A has moved down, S up, and AS shows two bands, the lower one larger."
    ))
def two_charges(c):
    inch(c)

    def at(p, z):
        return ((p - P0) / (P1 - P0) * W, H / 2 + z * H / 11)

    head(c, -0.45, H + 0.42, "(a)", pos="right")
    head(c, 2.82, H + 0.42, "(b)", pos="right")
    a, b = at(AZ, 0)[0], at(SZ, 0)[0]
    c.polygon([(a, 0), (b, 0), (b, H), (a, H)], fill=PALE, color=PALE, width=0.2, layer=BACK)
    c.segment((0, 0), (0, H), width=1.0)
    c.segment((0, H / 2), (W, H / 2), width=1.0)
    for z in (-4, -2, 0, 2, 4):
        c.segment(at(P0, z), (-0.05, at(P0, z)[1]), width=0.8)
        c.text((-0.09, at(P0, z)[1]), f"${z:+d}$" if z else "$0$", pos="left", gap=0)
    for p in (6.6, 7.0, 7.4):
        x = at(p, 0)[0]
        c.segment((x, 0), (x, -0.05), width=0.8)
        c.text((x, -0.17), f"{p:.1f}")
    c.segment((0, 0), (W, 0), width=1.0)
    say(c, W / 2, -0.4, "pH")
    say(c, -0.1, H + 0.17, "net charge", pos="right")
    for z0, col in ((AZ, DNA), (SZ, HOT)):
        lo, hi = max(P0, z0 - 5.3 / SLOPE), min(P1, z0 + 5.3 / SLOPE)
        c.segment(at(lo, (z0 - lo) * SLOPE), at(hi, (z0 - hi) * SLOPE), color=col, width=1.8)
        c.circle(at(z0, 0), 0.045, fill=col, color="white", width=0.8)
    say(c, a - 0.06, H / 2 - 0.15, "6.87", pos="left", color=DNA)
    say(c, b + 0.07, H / 2 + 0.14, "7.09", pos="right", color=HOT)
    head(c, *at(6.64, 0.9), "A", pos="right", color=DNA)
    head(c, *at(7.02, 2.5), "S", pos="right", color=HOT)
    x0 = 2.92
    for k, (name, bands) in enumerate((("A", [(-1, 0.13)]), ("S", [(1, 0.13)]), ("AS", [(-1, 0.13), (1, 0.085)]))):
        x = x0 + 0.27 + 0.55 * k
        c.rounded_rect(x - 0.22, 0.1, x + 0.22, H - 0.1, 0.03, fill=tint(RED, 0.93), color="muted", width=0.8, layer=BACK)
        c.segment((x - 0.22, H / 2), (x + 0.22, H / 2), color="muted", width=0.9, dash="dashed")
        for s, h in bands:
            y = H / 2 + s * 0.6
            c.rounded_rect(x - 0.17, y - h, x + 0.17, y + h, 0.04, fill=tint(RED, 0.25), color=RED, width=0.8)
        head(c, x, H + 0.17, name)
    c.segment((x0, H), (x0 + 1.64, H), width=1.6)
    c.segment((x0, 0), (x0 + 1.64, 0), width=1.6)
    c.text((x0 + 1.76, H), "$-$", gap=0)
    c.text((x0 + 1.76, 0), "$+$", gap=0)
    say(c, x0 + 0.82, -0.17, "pH 6.9")
    say(c, x0 + 0.82, -0.4, "dashed: the start", color="muted")
