"""F2, Chapter 11, fig:summary. The chapter in one picture: entropy, free energy, coupling."""

from _f2_11 import CODE, level, split_box, w
from _f2_kit import panels
from bhb.figlib import figure


def entropy(c):
    split_box(c, 0, 0.05, 1.2, 0.75, 4, 3, r=0.05)


def free(c):
    c.label((0, 0.52), r"\Delta G = \Delta H - T\,\Delta S")
    level(c, -0.5, 0.3, 0.25)
    level(c, -0.3, 0.5, -0.5)
    c.arrow((0, 0.25), (0, -0.48), color="accent", width=1.4)


def pays(c):
    level(c, -0.65, 0.65, 0.1, color="muted", width=0.8)
    c.arrow((-0.45, 0.1), (-0.45, 0.5), width=1.4)
    c.arrow((-0.05, 0.1), (-0.05, -0.58), color="accent", width=1.4)
    c.arrow((0.4, 0.1), (0.4, -0.18), color="energy", width=1.4)
    c.text((-0.12, -0.35), "ATP", pos="left", color="accent")
    c.text((0.4, -0.2), "net", pos="below", color="energy")


@figure("f2-11-summary", size=(w(0.95), 2.6),
        alt="Three panels. The left panel, entropy, shows a box split in two with dots spread across both halves and"
            " the relation S equals k log W. The middle panel, free energy, shows a downward arrow marked delta G"
            " equals delta H minus T delta S, negative, runs by itself. The right panel, coupling, shows a short"
            " upward arrow and a longer downward arrow joining into a single net downward arrow, marked ATP pays for"
            " the uphill step.")
def summary(c):
    panels(c, [("entropy", entropy, r"$S = k \ln W$"), ("free energy", free, r"negative:\\runs by itself"),
               ("coupling", pays, r"ATP pays for\\the uphill step")], pitch=1.67, high=2.2)
