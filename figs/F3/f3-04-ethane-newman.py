"""F3, Chapter 4, fig:f3-04-ethane-newman. Newman projections of the staggered and the eclipsed shape of ethane."""

from _f3_04 import newman
from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-ethane-newman",
    size=(5.02, 2.2),
    alt="Two Newman projections of ethane side by side, looking straight down the carbon-carbon bond. The"
    " front carbon is a dot with three bonds in a Y. The back carbon is a circle with three bonds from its"
    " rim. On the left, the staggered shape: the three back bonds sit in the gaps between the three front"
    " bonds, 60 degrees offset. It is labelled staggered, low energy. On the right, the eclipsed shape:"
    " the three back bonds hide behind the three front bonds, and are drawn a little to the side so that"
    " they can be seen. It is labelled eclipsed, high energy. An arrow between them reads turn 60 degrees,"
    " and a note gives the gap as about 12 kilojoules per mole.")
def ethane_newman(c):
    inch(c)
    H = {(k, i): "H" for k in ("front", "back") for i in range(3)}
    newman(c, (0.95, 0), (90, 210, 330), (30, 150, 270), words=H)
    newman(c, (4.05, 0), (90, 210, 330), (77, 197, 317), words={k: v for k, v in H.items() if k[0] == "front"})
    c.arrow((1.9, 0), (3.1, 0), width=1.0)
    c.text((2.5, 0.05), "turn 60 degrees", pos="above", color="muted")
    lines(c, (0.95, 0.82), "staggered|low energy", pos="above", gap=0)
    lines(c, (4.05, 0.82), "eclipsed|high energy", pos="above", gap=0)
    c.text((2.5, -0.85), "the difference is about 12 kilojoules per mole", pos="center", color="muted")
