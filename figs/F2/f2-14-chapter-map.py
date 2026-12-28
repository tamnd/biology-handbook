"""F2, Chapter 14, fig:chapter-map. The six stops of the chapter."""

from _f2_14 import CODE, acid_colour, hop, ion, molecule, w, whole
from _f2_kit import chapter_map as stops_map
from bhb.figlib import figure, tint


def gives(c, color):
    c.circle((-0.5, -0.2), 0.32, fill=tint("water", 0.4), width=0.9)
    c.circle((-0.1, -0.2), 0.16, fill=tint("accent", 0.75), color="accent", width=1.1)
    c.circle((0.62, -0.2), 0.32, fill=tint("energy", 0.4), width=0.9)
    hop(c, (-0.08, 0.02), (0.5, 0.18), high=0.4, width=1.2)


def pairs(c, color):
    for x in (-0.48, 0.48):
        c.rounded_rect(x - 0.36, -0.42, x + 0.36, 0.42, 0.1, width=1.0)
        c.circle((x - 0.08 if x < 0 else x, -0.05), 0.2, fill=tint("water", 0.4), width=0.8)
    c.circle((-0.3, 0.1), 0.13, fill=tint("accent", 0.75), color="accent", width=1.1)
    c.segment((-0.12, 0), (0.12, 0), width=1.4)


def waters(c, color):
    molecule(c, -0.45, -0.1, "O", (0, 110), 0, s=1.6, letters=False)
    molecule(c, 0.55, -0.1, "O", (52, -52), s=1.6, letters=False)
    hop(c, (-0.1, 0.1), (0.42, 0.18), high=0.35, width=1.2)


def ruler(c, color):
    for i in range(14):
        c.polygon([(-0.84 + 0.12 * i, -0.15), (-0.72 + 0.12 * i, -0.15), (-0.72 + 0.12 * i, 0.15), (-0.84 + 0.12 * i, 0.15)],
                  fill=acid_colour(i + 0.5), color=None)
    c.polygon([(-0.84, -0.15), (0.84, -0.15), (0.84, 0.15), (-0.84, 0.15)], width=1.0)
    c.text((-0.72, -0.2), "0", pos="below")
    c.text((0.62, -0.2), "14", pos="below")


def beakers(c, color):
    for x in (-0.46, 0.46):
        c.polygon([(x - 0.38, -0.5), (x + 0.38, -0.5), (x + 0.38, 0.35), (x - 0.38, 0.35)], fill=tint("water", 0.88), color=None)
        c.path([(x - 0.38, 0.55), (x - 0.38, -0.5), (x + 0.38, -0.5), (x + 0.38, 0.55)], width=1.1)
    for a, b, s in ((-0.62, -0.3, 1), (-0.3, -0.25, -1), (-0.65, 0.1, -1), (-0.32, 0.12, 1)):
        ion(c, a, b, s, r=0.11)
    for a, b in ((0.44, -0.28), (0.5, 0.1)):
        whole(c, a, b, r=0.11)


def body(c, color):
    c.spline([(-0.5, 0.75), (-0.42, 0.35), (-0.2, 0.42), (0.05, 0.3), (0.02, -0.12), (-0.3, -0.45), (-0.72, -0.38), (-0.8, -0.2),
              (-0.55, -0.12), (-0.62, 0.3), (-0.66, 0.72)], closed=True, fill="#e5b3a6", width=1.0)
    c.spline([(0.52, 0.42), (0.3, -0.02), (0.36, -0.32), (0.52, -0.4), (0.68, -0.32), (0.74, -0.02)], closed=True,
             fill="#c94f45", width=1.0)


@figure("f2-14-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right. What an acid does, a molecule handing a small hydrogen ion to"
            " another molecule. Conjugate pairs, two linked boxes, one with a hydrogen ion and one without. Water"
            " splits itself, two water molecules trading a hydrogen ion. The pH scale, a short ruler marked 0 to 14."
            " Strong and weak, two beakers, one fully split into ions and one mostly whole. The acids and bases of"
            " life, a stomach and a drop of blood. The last stop is drawn a little larger.")
def chapter_map(c):
    stops_map(c, [(r"What an\\acid does", gives), (r"Conjugate\\pairs", pairs), (r"Water splits\\itself", waters),
                  (r"The pH\\scale", ruler), (r"Strong\\and weak", beakers), (r"Acids and\\bases of life", body)], r=0.36)
