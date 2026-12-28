"""A1, Chapter 7, fig:a1-07-one-plan (01). One plan of a mollusc, and the same parts in a chiton, a clam, a snail and a squid."""

from _a1_07 import CODE, chiton, clam, head, lead, plan, say, snailcut, squid, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.40


@figure("a1-07-one-plan", size=(W, H), aspect="equal",
        alt="Above, a drawing of a common plan, cut from front to back: a cap of shell, the mantle under it, a cavity with a gill at the rear, a gut from the mouth to this "
            "cavity, a small toothed tongue in the mouth and a broad foot below. Below, four animals with the same colours. The chiton has eight plates and a long foot. "
            "The clam has a shell of two valves, no head and no tongue, a wedge of foot and a large gill. The snail has a coiled shell and a gut that ends above the head. "
            "The squid has a thin inner shell, arms and a funnel in the colour of the foot, and a thick mantle.")
def one_plan(c):
    c.view(0, W, 0, H)
    head(c, W / 2, H - 0.12, "a common plan")
    plan(c, W / 2, 2.29, 1.0)
    x, y = W / 2, 2.29
    say(c, 1.18, 2.97, "shell", pos="left")
    lead(c, (1.20, 2.97), (x - 0.62, y + 0.62))
    say(c, 1.18, 2.67, "mantle", pos="left")
    lead(c, (1.20, 2.67), (x - 0.83, y + 0.27))
    say(c, 1.18, 2.35, "mouth", pos="left")
    lead(c, (1.20, 2.35), (x - 1.08, y - 0.05))
    say(c, 1.18, 2.05, "radula", pos="left")
    lead(c, (1.20, 2.05), (x - 0.92, y - 0.08))
    say(c, 4.10, 2.97, "gut", pos="right")
    lead(c, (4.08, 2.97), (x + 0.44, y + 0.36))
    say(c, 4.10, 2.67, "gill", pos="right")
    lead(c, (4.08, 2.67), (x + 0.78, y + 0.18))
    say(c, 4.10, 2.35, "mantle cavity", pos="right")
    lead(c, (4.08, 2.35), (x + 0.70, y - 0.02))
    say(c, 4.10, 2.05, "foot", pos="right")
    lead(c, (4.08, 2.05), (x + 0.70, y - 0.25))
    c.segment((0.1, 1.74), (W - 0.1, 1.74), color="muted", width=0.7)
    y = 1.08
    for xx, draw, name, words in ((0.66, chiton, "chiton", "eight plates"), (1.88, clam, "clam", "no head"), (3.26, snailcut, "snail", "a twisted body"),
                                  (4.565, squid, "squid", "foot: arms, funnel")):
        draw(c, xx, y, {"squid": 0.59, "clam": 0.49, "chiton": 0.58, "snail": 0.57}[name])
        head(c, xx, 0.40, name)
        say(c, xx, 0.18, words)
