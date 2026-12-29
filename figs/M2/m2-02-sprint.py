"""M2, Chapter 2, fig:m2-02-sprint (section 5). The handover of the phosphate, and the store in a sprint."""

from _m2_02 import Plot, coin, inch, lines, molecule, phosphate, push, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.52
P = Plot((0.50, 0.50, 5.1, 1.98), (0, 4), (0, 100))
SHARE = [(r"\strut at rest", 100), (r"\strut after 6 s|of sprint", 43), (r"\strut after 30 s|of sprint", 17), (r"\strut 3.8 min of rest|after the 30 s", 79)]


@figure("m2-02-sprint", size=(W, H), aspect="equal",
        alt="A chart of the phosphocreatine that is left in the thigh muscle, in percent of the value at rest. Four columns: 100 at rest, 43 after a sprint of 6 seconds, "
            "17 after a sprint of 30 seconds, and 79 after 3.8 minutes of rest that follow. Above, three small pictures of the handover: phosphocreatine gives its "
            "phosphate disc to a coin of ADP with two dots, and a coin of ATP with three dots and free creatine come out.")
def sprint(c):
    c.view(0, W, 0, H)
    inch(c)
    # the handover in three pictures
    y = 3.20
    for k, x in enumerate((0.85, 2.60, 4.35)):
        molecule(c, (x - 0.35, y), 0.14)
        at = [(x - 0.12, y), (x + 0.04, y + 0.0), None][k]
        coin(c, (x + 0.38, y), n=3 if k == 2 else 2, r=0.13, word=None)
        if at:
            phosphate(c, at, r=0.09)
    push(c, (2.66, y + 0.12), (2.92, y + 0.16), bend=0.07)
    for x in (1.72, 3.47):
        c.arrow((x - 0.18, y), (x + 0.18, y), color="ink", width=1.2)
    for x, left, right in ((0.85, "phosphocreatine", "ADP"), (4.35, "creatine", "ATP")):
        say(c, x - (0.28 if k == 0 else 0.30), y - 0.27, left, gap=0)
        c.label((x + (0.47 if x < 1 else 0.38), y - 0.27), rf"\mathrm{{{right}}}", pos="center")
    say(c, 2.60, y - 0.27, "the phosphate moves", gap=0)
    c.path([(0.2, 2.68), (W - 0.2, 2.68)], color="light", width=0.8)
    # the columns
    for v in range(0, 101, 25):
        a = P(0, v)
        c.path([a, (a[0] - 0.05, a[1])], color="ink", width=0.8)
        c.label((a[0] - 0.05, a[1]), f"{v}", pos="left", gap=3)
    say(c, 0.06, 2.42, r"phosphocreatine left, \% of the value at rest", pos="right", gap=0)
    for k, (words, v) in enumerate(SHARE):
        a, b = P(k + 0.27, 0), P(k + 0.73, v)
        c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=tint("accent", 0.35) if k in (1, 2) else tint("ink", 0.62), color="white", width=0.6)
        c.label(((a[0] + b[0]) / 2, b[1]), rf"{v}", pos="above", gap=3)
        lines(c, ((a[0] + b[0]) / 2, a[1] - 0.06), words, pos="below", gap=0)
    c.path([P(0, 100), P(0, 0), P(4, 0)], color="ink", width=1.0)
