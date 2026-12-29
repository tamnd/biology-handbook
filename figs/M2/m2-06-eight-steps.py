"""M2, Chapter 6, fig:m2-06-eight-steps. The eight products as structures, with the two new carbon atoms full."""

from _m2_06 import Mol, card, coin, diamond, disc, dots, inch, lines, square
from bhb.figlib import figure

PANELS = 8
W, H = 1.30, 1.55
ENDS = dict(a="O1 C1 150 =; O2:O- C1 270", b="O3 C5 30 =; O4:O- C5 270")
# the title, the atoms, the old carbon atoms, the new ones, what leaves or comes
STEPS = [
    ("citrate", f"C1 0,0; {ENDS['a']}; C2 C1 30; C3 C2 -30; C4 C3 30; C5 C4 -30; {ENDS['b']}; O5:OH C3 90; C6 C3 270; O6 C6 210 =; O7:O- C6 330",
     "C1 C2 C3 C6", "C4 C5", None),
    ("isocitrate", f"C1 0,0; {ENDS['a']}; C2 C1 30; O5:OH C2 90; C3 C2 -30; C4 C3 30; C5 C4 -30; {ENDS['b']}; C6 C3 270; O6 C6 210 =; O7:O- C6 330",
     "C1 C2 C3 C6", "C4 C5", None),
    ("2-oxoglutarate", f"C1 0,0; {ENDS['a']}; C2 C1 30; O5 C2 90 =; C3 C2 -30; C4 C3 30; C5 C4 -30; {ENDS['b']}", "C1 C2 C3", "C4 C5", "co2 nadh"),
    ("succinyl-CoA", f"C2 0,0; O5 C2 150 =; S C2 270; C3 C2 30; C4 C3 -30; C5 C4 30; O3 C5 90 =; O4:O- C5 -30", "C2 C3", "C4 C5", "co2 nadh"),
    ("succinate", "C1 0,0; O1 C1 150 =; O2:O- C1 270; C2 C1 30; C4 C2 -30; C5 C4 30; O3 C5 90 =; O4:O- C5 -30", "C1 C2", "C4 C5", "coin"),
    ("fumarate", "C1 0,0; O1 C1 150 =; O2:O- C1 270; C2 C1 30; C4 C2 -30 =; C5 C4 30; O3 C5 90 =; O4:O- C5 -30", "C1 C2", "C4 C5", "fadh"),
    ("malate", "C1 0,0; O1 C1 150 =; O2:O- C1 270; C2 C1 30; O5:OH C2 90; C4 C2 -30; C5 C4 30; O3 C5 90 =; O4:O- C5 -30", "C1 C2", "C4 C5", None),
    ("oxaloacetate", "C1 0,0; O1 C1 150 =; O2:O- C1 270; C2 C1 30; O5 C2 90 =; C4 C2 -30; C5 C4 30; O3 C5 90 =; O4:O- C5 -30", "C1 C2", "C4 C5", "nadh"),
]
SHIFT = {0: (-0.36, 0.12), 1: (-0.36, 0.12)}


@figure(
    "m2-06-eight-steps",
    size=(5.33, 3.25),
    alt=(
        "Eight numbered cards in two rows, each with the structure of one product. 1 citrate with six carbon atoms, 2 isocitrate"
        " with six, 3 2-oxoglutarate with five, 4 succinyl-CoA with four and the S of coenzyme A, 5 succinate, 6 fumarate with a"
        " double bond in the middle, 7 malate with OH, 8 oxaloacetate with a double bond to oxygen in its place. In each the two"
        " carbon atoms at the right end are full discs, the others are open. Carbon dioxide with an open disc and NADH leave at 3"
        " and 4, GTP or ATP at 5, FADH2 at 6, NADH at 8."
    ))
def eight_steps(c):
    inch(c)
    for i, (name, spec, old, new, extra) in enumerate(STEPS):
        x, y = (W + 0.035) * (i % 4), -(H + 0.1) * (i // 4)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        c.text((x, y + H / 2 - 0.13), r"\textbf{" + str(i + 1) + "}~" + name)
        dx, dy = SHIFT.get(i, (-0.36, 0.05) if i == 2 else (-0.27, 0.05))
        m = Mol(c, (x + dx, y + dy), spec, b=0.21)
        if i == 3:
            c.label(m["S"], r"{-}\mathrm{CoA}", pos="right", gap=0.8)
        dots(c, m, old)
        dots(c, m, new, "accent")
        yy = y - H / 2 + 0.16
        for k, what in enumerate((extra or "").split()):
            xx = x - 0.47 + 0.55 * k if extra.count(" ") else x - 0.2
            if what == "co2":
                disc(c, (xx, yy), None, 0.05)
                c.label((xx + 0.07, yy), r"\mathrm{CO_{2}}", pos="right", gap=0)
            elif what == "nadh":
                square(c, (xx, yy), r=0.05)
            elif what == "coin":
                coin(c, (x - 0.38, yy), word=None)
                c.text((x - 0.28, yy), "GTP or ATP", pos="right", gap=0)
            elif what == "fadh":
                diamond(c, (xx, yy), r=0.075)
