"""A2, Chapter 1, fig:a2-01-spleen (Section 1). The spleen from the front and from the left side, behind the ribs."""

from _a2_01 import clipped, head, lead, say, trunk, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.5
LOW, HIGH = 985, 1475


@figure("a2-01-spleen", size=(W, H), aspect="equal", alt="The trunk from the front and from the left side with the ribs. The spleen lies high up at the left side of the body, behind the lower ribs and nearer to the back than to the front.")
def spleen(c):
    c.view(0, W, 0, H)
    s = 2.92 / (HIGH - LOW)
    b = Body(c, at=(1.52, 0.28), s=s, about=(0, LOW))
    trunk(c, b, LOW, HIGH)
    clipped(c, b, "skeleton/spine", LOW, HIGH, fill="white", color="muted", width=0.5)
    b.draw("belly/liver", fill=TONE["liver"], width=0.6)
    b.draw("belly/stomach", fill=TONE["gut"], width=0.6)
    b.draw("belly/spleen", fill="accent", width=0.8)
    b.draw("skeleton/ribs", "skeleton/costal-cartilages", "skeleton/sternum", fill=None, color="ink", width=0.55)
    head(c, 1.52, H - 0.12, "from the front")
    say(c, 0.55, 0.13, "right")
    say(c, 2.50, 0.13, "left")
    d = Body(c, view="side", at=(4.32, 0.28), s=s, about=(-15, LOW))
    trunk(c, d, LOW, HIGH, view="side")
    clipped(c, d, "skeleton/spine", LOW, HIGH, fill="white", color="muted", width=0.5)
    d.draw("belly/stomach", fill=TONE["gut"], width=0.6)
    d.draw("belly/spleen", fill="accent", width=0.8)
    d.draw("skeleton/ribs", "skeleton/costal-cartilages", "skeleton/sternum", fill=None, color="ink", width=0.55)
    head(c, 4.32, H - 0.12, "from the left")
    say(c, 3.80, 0.13, "front")
    say(c, 4.86, 0.13, "back")
    lead(c, b.p(100, 1165), (3.24, 1.62), d.p(-45, 1165))
    say(c, 3.24, 1.74, "spleen")
