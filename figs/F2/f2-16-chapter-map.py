"""F2, Chapter 16, fig:chapter-map. The path of the chapter: from the move of electrons to the metals of life."""

from _f2_16 import CODE, COPPER, ZINC, beaker, electron, haem, hop, w  # noqa: F401
from _f2_kit import chapter_map
from bhb.figlib import figure, tint


def halves(c, color):
    c.circle((-0.5, -0.2), 0.36, fill=tint("energy", 0.5), width=0.9)
    c.circle((0.5, -0.2), 0.36, fill=tint("water", 0.5), width=0.9)
    hop(c, (-0.5, 0.26), (0.5, 0.26), high=0.4, width=1.1)
    electron(c, 0, 0.66, 0.1)


def number(c, color):
    c.circle((0, 0), 0.62, fill="#d5d5d5", width=0.9)
    c.label((0, 0), r"{+}4", pos="center")


def agents(c, color):
    beaker(c, 0, -0.72, 1.1, 1.15, full=0.75)
    c.polygon([(-0.14, 0.86), (0.14, 0.86), (0.08, -0.4), (-0.08, -0.4)], fill=ZINC, width=0.8)
    for x in (-0.28, -0.12, 0.04, 0.2, 0.34):
        c.circle((x, -0.64), 0.08, fill=COPPER, width=0.3)


def half(c, color):
    for x, y in ((-0.18, 0.36), (0.18, -0.36)):
        c.rounded_rect(x - 0.6, y - 0.22, x + 0.6, y + 0.22, 0.08, fill="#f0f0f0", width=0.9)
    for x in (-0.14, 0.14):
        electron(c, x, 0.36, 0.07)
        c.arrow((x, 0.26), (x, -0.42), color="accent", width=0.9)


def pull(c, color):
    c.arrow((-0.1, -0.85), (-0.1, 0.9), width=1.1)
    for y in (-0.6, -0.3, 0.0, 0.3, 0.6):
        c.segment((-0.22, y), (0.02, y), width=0.9)
    c.circle((0.35, 0.5), 0.15, fill=tint("water", 0.3), width=0.8)
    c.circle((0.35, -0.5), 0.15, fill=tint("energy", 0.3), width=0.8)


def metals(c, color):
    haem(c, 0, 0, 0.82, tilt=1, iron=0.2, nitrogen=0.1)


STOPS = [(r"Two\\half-stories", halves), (r"The oxidation\\number", number),
         (r"Oxidising\\and reducing\\agents", agents), (r"Half-\\reactions", half), (r"The pull on\\electrons", pull),
         (r"The metals\\of life", metals)]


@figure("f2-16-chapter-map", size=(w(1), 1.6),
        alt="A path with six stops, left to right on a rising line. Two half-stories, one substance loses electrons"
            " and one gains. The oxidation number, a count of electrons on an atom. Oxidising and reducing agents, who"
            " gives and who takes. Half-reactions, split the reaction and add the halves. The pull on electrons, cell"
            " potential and the electrochemical series. The metals of life, the iron of haem and of breathing. The"
            " last stop is drawn a little larger.")
def chapter_path(c):
    chapter_map(c, STOPS, r=0.36)
