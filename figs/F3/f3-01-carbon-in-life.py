"""F3, Chapter 1, fig:f3-01-carbon-in-life. The main elements of the body by mass, as bars.

Shares by mass from the open data of Milo and Phillips (milo2015): O 65, C 18, H 10, N 3, and about 4 for the rest.
"""

from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-01-carbon-in-life",
    size=(4.49, 2.2),
    alt="A horizontal bar chart of the main elements of the human body by mass. Oxygen is the longest bar at"
    " about 65 percent, then carbon at about 18 percent drawn in the accent colour, then hydrogen at about"
    " 10 percent, nitrogen at about 3 percent, and a short bar for all the other elements together at"
    " about 4 percent. A note says oxygen is high because the body is mostly water, and that carbon is"
    " about half of the dry weight.")
def carbon_in_life(c):
    inch(c)
    rows = [
        ("oxygen", 65, "water"),
        ("carbon", 18, "accent"),
        ("hydrogen", 10, "muted"),
        ("nitrogen", 3, "dna"),
        ("all others", 4, "light"),
    ]
    for i, (name, share, color) in enumerate(rows):
        y = -0.33 * i
        c.polygon(
            [(0, y - 0.11), (0.043 * share, y - 0.11), (0.043 * share, y + 0.11), (0, y + 0.11)],
            fill=tint(color, 0 if color == "accent" else 0.55),
            color="ink",
            width=0.7,
        )
        c.text((-0.05, y), name, pos="left")
        c.label((0.043 * share + 0.05, y), rf"{share}\%", pos="right")
    c.segment((0, 0.2), (0, -1.52), width=0.9)
    lines(
        c,
        (1.45, -0.62),
        "oxygen is high because|the body is mostly water;|carbon is about half|of the dry weight",
        pos=-22,
        align="left",
        gap=0,
        color="muted",
    )
