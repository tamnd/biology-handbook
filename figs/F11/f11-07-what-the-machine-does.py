"""F11, Chapter 7, fig:what-the-machine-does. The ring of breath and blood, and the machine that moves the air."""

from _f11_07 import CODE, card, go, mid, tint, w, words  # noqa: F401
from bhb.figlib import figure


def pair(c, x0):
    """The lungs and the heart, which work in both panels."""
    card(c, x0 + 2.0, 1.2, "lungs", 0.72, fill=tint("series1", 0.72))
    card(c, x0 + 0.5, 1.2, "heart", 0.72, fill=tint("series1", 0.72))
    go(c, (x0 + 1.62, 1.2), (x0 + 0.89, 1.2))
    mid(c, x0 + 2.0, 0.82, ("take in", "oxygen"))
    mid(c, x0 + 0.5, 0.82, ("moves", "the blood"))


@figure("f11-07-what-the-machine-does", size=(w(1), 3.0), aspect="equal",
        alt="Two diagrams of boxes and arrows. Panel a, a ring: the brain orders the breath, the lungs take in oxygen, "
            "the heart moves the blood, and the blood feeds the brain. Panel b: the box of the brain has a dashed edge "
            "and gives no order. A machine moves the air instead, and the lungs and the heart still work.")
def what_the_machine_does(c):
    x0 = 0.0
    pair(c, x0)
    card(c, x0 + 1.25, 2.6, "brain", 0.72, fill=tint("series1", 0.72))
    go(c, (x0 + 1.45, 2.39), (x0 + 1.92, 1.41))
    go(c, (x0 + 0.58, 1.41), (x0 + 1.05, 2.39))
    words(c, x0 + 1.78, 2.05, ("orders", "the breath"))
    words(c, x0 + 0.72, 2.05, ("blood feeds", "the brain"), pos="left")
    mid(c, x0 + 1.3, 0.3, "(a)~a ring that closes")
    x0 = 2.72
    c.segment((2.72, 0.2), (2.72, 2.85), color="muted", width=0.7)
    pair(c, x0)
    card(c, x0 + 0.62, 2.6, "brain", 0.72, dash="dashed")
    mid(c, x0 + 0.62, 2.12, ("gives", "no order"))
    card(c, x0 + 1.95, 2.6, "machine", 0.86, fill=tint("muted", 0.75))
    go(c, (x0 + 1.98, 2.39), (x0 + 1.98, 1.41))
    words(c, x0 + 1.88, 1.98, ("moves", "the air"), pos="left")
    mid(c, x0 + 1.3, 0.3, "(b)~a machine moves the air")
