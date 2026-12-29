"""E4, Chapter 12, fig:e4-12-lystrosaurus (06-who-ended-and-who-lived.md). (a) Lystrosaurus beside a person: the skull, 21 cm long, in
outline after the measurements of botha2020; the body is restored after the descriptions in ray2006 and its length of 90 cm
is an estimate. (b) A shell of Claraia, 3 cm wide, redrawn as a type after the shells listed in pbdbclaraia2026."""

from _e4_12 import bar, box, claraia, lead, lystrosaurus, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio.bodies import person

W, H = w(1), 3.36
CM = 0.0162                                        # inches on the page for one centimetre, panel (a)


@figure("e4-12-lystrosaurus", size=(W, H), aspect="equal",
        alt="Two panels. (a) Lystrosaurus from the side, about 90 centimetres long, with a tall skull, a beak, two tusks, a barrel body, stout legs and a "
            "short tail. The skull has a full line and the body a dashed outline. A person of 1.7 metres stands beside it. (b) A flat round shell of Claraia with "
            "a straight hinge and fine rays.")
def lystro(c):
    c.view(0, W, 0, H)
    ground = 0.42
    box(c, 0, ground - 0.09, 3.6, ground, tint("membrane", 0.72))
    c.segment((0, ground), (3.6, ground), color="ink", width=0.8)
    person(c, at=(0.68, ground), level=1, long=170 * CM)
    lystrosaurus(c, 1.62, ground, CM)
    lead(c, (1.62 + 82 * CM, ground + 43 * CM), (1.62 + 78 * CM, 1.3))
    say(c, 1.62 + 76 * CM, 1.43, "skull")
    lead(c, (1.62 + 34 * CM, ground + 44 * CM), (1.62 + 30 * CM, 1.3))
    say(c, 1.62 + 24 * CM, 1.43, "body, restored")
    bar(c, 1.62 + 20 * CM, 0.14, 50 * CM, "50 cm")
    say(c, 2.3, H - 0.12, r"(a)~\textit{Lystrosaurus}")
    say(c, 4.5, H - 0.12, r"(b)~\textit{Claraia}")
    claraia(c, 4.5, 1.85, 1.35, rays=0.6, width=1.0)
    bar(c, 4.5 - 0.225, 0.95, 0.45, "1 cm")
