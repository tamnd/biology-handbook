"""F3, Chapter 14, fig:f3-14-oxygen-ros. Oxygen takes electrons one at a time on its way to water."""

from _f3_14 import rad
from _f3_kit import CODE, chem, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-14-oxygen-ros",
    size=(5.29, 2.3),
    alt="A row of five species, left to right, each reached by adding an electron. First O 2 with two dots"
    " marked, labelled oxygen, a radical twice over. An arrow labelled plus one electron leads to O 2 with"
    " a minus sign and a dot, labelled superoxide, a radical. An arrow labelled plus one electron and two"
    " protons leads to H 2 O 2, labelled hydrogen peroxide, not a radical. A red arrow labelled plus one"
    " electron, the O-O bond breaks, leads to O H with a dot, labelled hydroxyl radical, the most"
    " reactive. A last arrow labelled plus one electron and one proton leads to H 2 O, labelled water,"
    " safe. The three radicals stand in red rounds and carry dots, and the two others stand in blue"
    " rounds. A caption reads the middle steps are the reactive species that a cell must pass quickly.")
def oxygen_ros(c):
    inch(c)
    xs = [0.42 + 1.11 * i for i in range(5)]
    y = 0.35
    for i, (x, words) in enumerate(
        zip(
            xs,
            (
                "oxygen,|a radical|twice over",
                "superoxide,|a radical",
                "hydrogen|peroxide,|not a radical",
                "hydroxyl|radical, the|most reactive",
                "water,|safe",
            ),
            strict=True,
        )
    ):
        hot = i in (0, 1, 3)
        c.circle(
            (x, y),
            0.27,
            fill=tint("accent", 0.55 if i == 3 else 0.85) if hot else tint("water", 0.8),
            color="accent" if hot else "muted",
            width=1.0,
        )
        lines(c, (x, y - 0.36), words, pos="below", gap=0, color="accent" if hot else "ink")
    rad(c, (xs[0], y), "O2")
    c.point((xs[0] - 0.155, y + 0.02), color="accent", r=1.5)
    c.label((xs[1] - 0.02, y), r"\mathrm{O_2^{-}}", pos="center")
    c.point((xs[1] + 0.15, y - 0.02), color="accent", r=1.5)
    chem(c, (xs[2], y), "H2O2")
    rad(c, (xs[3] + 0.02, y), "OH", side="left")
    chem(c, (xs[4], y), "H2O")
    for i, over in enumerate(("+e-", "+e-, 2H+", "+e-", "+e-, H+")):
        c.arrow((xs[i] + 0.31, y), (xs[i + 1] - 0.31, y), width=1.3, color="accent" if i == 2 else "ink")
        over = (
            over.replace("e-", "\\mathrm{e}^{-}")
            .replace("2H+", "\\,2\\mathrm{H}^{+}")
            .replace("H+", "\\,\\mathrm{H}^{+}")
            if i != 1
            else "+\\mathrm{e}^{-},\\,2\\mathrm{H}^{+}"
        )
        c.label(((xs[i] + xs[i + 1]) / 2, y + 0.3), over, pos="above", gap=0, color="ink")
    lines(c, ((xs[2] + xs[3]) / 2, y + 0.52), "the O-O bond breaks", pos="above", gap=0, color="accent")
    lines(
        c,
        (2.64, -0.72),
        "the middle steps are the reactive species|that a cell must pass quickly",
        pos="below",
        gap=0,
        color="muted",
    )
