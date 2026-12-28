"""F3, Chapter 16, fig:f3-16-chromatography. Three stages of a run on paper: a spot, a smear, and three separate
bands."""

from _f3_kit import CODE, inch, lines, spot  # noqa: F401
from bhb.figlib import BACK, figure, tint


@figure("f3-16-chromatography",
    size=(4.75, 2.9),
    alt="Three stages of a paper chromatography run, left to right. In the first a strip of paper hangs in a"
    " shallow layer of solvent in a jar, with a single dark spot near the bottom, labelled a mixture. In"
    " the second the solvent has climbed partway and the spot has begun to spread into bands of different"
    " colours. In the third the solvent has climbed near the top and the mixture has separated into three"
    " bands at three heights, labelled from the bottom polar, it sticks and moves little; between the two;"
    " and at the top non-polar, it runs with the solvent. A caption reads each pigment moves by how"
    " strongly it sticks.")
def chromatography(c):
    inch(c)
    base = -0.8
    for i, (x, front) in enumerate(((0.62, 0.27), (1.95, 0.85), (3.28, 1.42))):
        for s in (-1, 1):
            c.segment((x + s * 0.45, base), (x + s * 0.45, base + 1.75), width=1.1)
        c.segment((x - 0.45, base), (x + 0.45, base), width=1.1)
        c.path(
            [(x - 0.44, base + 0.01), (x + 0.44, base + 0.01), (x + 0.44, base + 0.2), (x - 0.44, base + 0.2)],
            closed=True,
            fill=tint("water", 0.55),
            color=None,
            layer=BACK,
        )
        c.path(
            [(x - 0.17, base + 0.08), (x + 0.17, base + 0.08), (x + 0.17, base + 1.6), (x - 0.17, base + 1.6)],
            closed=True,
            fill="white",
            color="muted",
            width=0.9,
        )
        c.path(
            [
                (x - 0.165, base + 0.085),
                (x + 0.165, base + 0.085),
                (x + 0.165, base + front),
                (x - 0.165, base + front),
            ],
            closed=True,
            fill=tint("water", 0.75),
            color=None,
        )
        c.segment((x - 0.28, base + 1.6), (x + 0.28, base + 1.6), width=1.6)
        c.segment((x - 0.17, base + front), (x + 0.17, base + front), color="water", width=1.0)
        if i == 0:
            c.circle((x, base + 0.36), 0.055, fill=tint("plastid", 0.05), color=None)
            spots = ()
        elif i == 1:
            spots = ((0.42, "membrane"), (0.54, "plastid"), (0.67, "rna"))
        else:
            spots = ((0.47, "membrane"), (0.83, "plastid"), (1.28, "rna"))
        for h, color in spots:
            c.rounded_rect(
                x - 0.13, base + h - 0.05, x + 0.13, base + h + 0.05, 0.045, fill=tint(color, 0.2), color=None
            )
        lines(
            c,
            (x, base - 0.1),
            ("a mixture:|one dark spot", "it spreads|into bands", "three pigments|apart")[i],
            pos="below",
            gap=0,
        )
    for x in (1.13, 2.46):
        c.arrow((x, 0.05), (x + 0.3, 0.05), color="muted", width=1.1)
    for h, words in (
        (0.47, "polar: it sticks|and moves little"),
        (0.83, "between the two"),
        (1.28, "non-polar: it runs|with the solvent"),
    ):
        c.segment((3.28 + 0.15, base + h), (3.8, base + h), color="muted", width=0.7)
        lines(c, (3.84, base + h), words, pos="right", align="left", gap=0)
    c.text((2.4, -1.4), "each pigment moves by how strongly it sticks", pos="center", color="muted")
