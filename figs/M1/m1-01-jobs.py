"""M1, Chapter 1, fig:m1-01-jobs (section 4). Eight jobs of proteins, one protein for each."""

from _m1_01 import Inch, bar, bio, mol, protein, say, sugars, tint, w
from bhb.figlib import figure

W, H = w(1), 3.55
S = 0.0140
BW, BH = 1.27, 1.53
NAMES = ["1  speeds up", "2  holds", "3  carries", "4  moves", "5  lets through", "6  passes a message", "7  defends", "8  packs DNA"]


@figure("m1-01-jobs", size=(W, H), aspect="equal",
        alt="A grid of eight boxes in two rows. Upper row: 1 speeds up a reaction, amylase with a cut sugar chain; 2 holds, a piece of a collagen rod; 3 carries, haemoglobin with "
            "four oxygen molecules; 4 moves, a myosin head on a string of actin. Lower row: 5 lets through, a channel in a membrane with water molecules passing; 6 passes a "
            "message, a receptor in a membrane with a small signal on its outer side; 7 defends, an antibody with a target at each of its two arms; 8 packs and reads DNA, DNA "
            "wound round a spool of proteins. A bar marks ten nanometres.")
def jobs(c):
    c.view(0, W * S, 0, H * S)
    p = Inch(c, S)
    at = []
    for k, words in enumerate(NAMES):
        x, y = BW / 2 + 0.01 + (BW + 0.063) * (k % 4), H - 0.02 - BH / 2 - (BH + 0.07) * (k // 4)
        p.rounded_rect(x - BW / 2, y - BH / 2, x + BW / 2, y + BH / 2, 0.07, color="muted", width=0.7)
        say(p, x, y - BH / 2 + 0.16, words)
        at.append((x, y + 0.14))
    water = dict(fill=tint("water", 0.35), color="water", width=0.6)

    x, y = at[0]
    protein(p, "amylase", x, y - 0.05)
    sugars(p, [(x - 0.52 + 0.085 * k, y + 0.40) for k in range(5)], r=0.038, width=1.1)
    sugars(p, [(x + 0.14 + 0.085 * k, y + 0.45) for k in range(5)], r=0.038, width=1.1)

    x, y = at[1]
    for d in (-0.22, 0.0, 0.22):
        protein(p, "collagen", x + d * 0.6, y, angle=80)

    x, y = at[2]
    protein(p, "haemoglobin", x, y, level=2)
    for u, v in ((-0.36, 0.36), (0.36, 0.36), (-0.36, -0.36), (0.36, -0.36)):
        for d in (-0.032, 0.032):
            p.circle((x + u + d, y + v), 0.04, n=36, fill="white", color="ink", width=0.9)

    x, y = at[3]
    protein(p, "actin", x, y - 0.29, level=1)
    protein(p, "myosin", x + 0.11, y + 0.24, angle=-14, level=2)

    for k, name in ((4, "aquaporin"), (5, "receptor")):
        x, y = at[k]
        bio.membrane(c, at=(x * S, y * S), long=14 * bio.NM, proteins=(), level=1)
        q = mol.protein(c, name, at=(x * S, y * S), level=1).outline
        p.polygon(q / S, fill=tint("protein", 0.5), color="protein", width=0.6)
    x, y = at[4]
    for v in (0.50, 0.40, -0.40, -0.50):
        p.circle((x, y + v), 0.035, n=36, **water)
    x, y = at[5]
    p.polygon([(x - 0.06, y + 0.42), (x + 0.06, y + 0.42), (x, y + 0.31)], fill=tint("signal", 0.35), color="signal", width=0.9)

    x, y = at[6]
    protein(p, "antibody", x, y - 0.08, level=2)
    for u, v in ((-0.50, 0.38), (0.42, 0.46)):
        p.polygon([(x + u, y + v + 0.07), (x + u + 0.08, y + v), (x + u, y + v - 0.07), (x + u - 0.08, y + v)], fill=tint("ink", 0.35), color="ink", width=0.8)
    x, y = at[7]
    protein(p, "nucleosome", x, y, level=2)
    bar(p, W / 2, 0.22, 0.010, "10~nm")
