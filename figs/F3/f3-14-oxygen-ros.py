"""F3, Chapter 14, fig:oxygen-ros. The ladder of reactive oxygen species, from O2 down to water."""

from _f3_14 import CODE, radical_dot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A ladder of five species, left to right, each reached by adding an electron. First O 2 with two dots marked,"
       " labelled oxygen, a radical twice over. An arrow plus one electron leads to superoxide O 2 minus with a dot,"
       " a radical. An arrow plus one electron and two protons leads to hydrogen peroxide H 2 O 2, not a radical,"
       " with a side arrow showing its oxygen-to-oxygen bond breaking to the hydroxyl radical dot O H, the most"
       " reactive. A last arrow plus electrons and protons leads to water H 2 O, safe.")


@figure("f3-14-oxygen-ros", size=(w(1), 2.5), aspect="auto", alt=ALT)
def oxygen_ros(c):
    y = 1.5
    species = [
        (0.7, r"\mathrm{O_2}", "oxygen", True, 2),
        (2.0, r"\mathrm{O_2^{-}}", "superoxide", True, 1),
        (3.3, r"\mathrm{H_2O_2}", "hydrogen peroxide", False, 0),
        (4.7, r"\mathrm{{\cdot}OH}", "hydroxyl radical", True, 0),
        (6.0, r"\mathrm{H_2O}", "water", False, 0),
    ]
    labels = ["+ e", "+ e, 2 H", "", "+ e, H"]
    for i, (x, lab, name, is_rad, dots) in enumerate(species):
        c.label((x, y), lab, pos="center", size="small", color="ink")
        if dots == 2:
            radical_dot(c, (x, y), angle_deg=70, dist=0.3, color="accent")
            radical_dot(c, (x, y), angle_deg=110, dist=0.3, color="accent")
        elif dots == 1 and is_rad:
            radical_dot(c, (x, y), angle_deg=90, dist=0.3, color="accent")
        tag = "radical" if is_rad else "not a radical"
        c.text((x, y - 0.42), name, pos="center", size="scriptsize", color="mutedtext")
        c.text((x, y - 0.62), tag, pos="center", size="scriptsize", color=("accent" if is_rad else "muted"))

    # arrows between the first four, then the break to hydroxyl, then to water
    for i in range(3):
        x0 = species[i][0] + 0.35
        x1 = species[i + 1][0] - 0.35
        c.arrow((x0, y), (x1, y), color="ink", width=0.8)
        if labels[i]:
            c.text(((x0 + x1) / 2, y + 0.18), labels[i], pos="center", size="scriptsize", color="ink")
    # break of H2O2 to hydroxyl (downward-ish) — draw as arrow to the 4th
    c.arrow((species[2][0] + 0.35, y), (species[3][0] - 0.25, y), color="accent", width=0.8)
    c.text(((species[2][0] + species[3][0]) / 2, y + 0.18), "O-O breaks", pos="center", size="scriptsize",
           color="accent")
    c.arrow((species[3][0] + 0.25, y), (species[4][0] - 0.25, y), color="ink", width=0.8)
