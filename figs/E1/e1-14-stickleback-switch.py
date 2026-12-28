"""E1, Chapter 14, fig:e1-14-stickleback-switch (03). The gene Pitx1 with its switches in three fish."""

from _e1_14 import CODE, dna, gene, stickleback, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.45


def row(c, y, tag, name, pelvis, back=False, belly=True):
    c.text((0.02, y + 0.42), f"({tag})~~{name}", pos="right", gap=0, color="mutedtext")
    if pelvis:
        dna(c, 0.05, 3.1, y)
        c.circle((0.55, y), 0.11, fill="accent", color="ink", width=0.9)
    else:
        dna(c, 0.05, 0.36, y)
        dna(c, 0.74, 3.1, y)
        c.path([(0.36, y), (0.74, y)], color="muted", width=0.9, dash="dashed")
    c.circle((1.45, y), 0.11, fill=tint("ink", 0.6), color="ink", width=0.9)
    gene(c, 2.05, 2.8, y, h=0.15, fill="white")
    c.text((2.425, y), "\\textit{Pitx1}")
    if back:
        c.circle((0.55, y - 0.36), 0.11, fill="accent", color="ink", width=0.9)
        dna(c, 0.3, 1.75, y - 0.36, color="ink", width=1.4)
        c.circle((0.55, y - 0.36), 0.11, fill="accent", color="ink", width=0.9)
        gene(c, 0.92, 1.62, y - 0.36, h=0.14, fill="white")
        c.text((1.27, y - 0.36), "\\textit{Pitx1}")
        c.text((1.85, y - 0.36), "put in", pos="right", gap=0, color="mutedtext")
    stickleback(c, 3.35, y + 0.08, 1.85, belly=belly, width=0.7)


@figure("e1-14-stickleback-switch", size=(W, H), aspect="equal",
        alt="Three rows. Each row has a line of DNA on the left, with a box for the gene Pitx1 and two small round"
            " switches, one for the face and one for the pelvis, and an outline of a fish on the right. Row a, sea"
            " fish: both switches are there, and the fish has a belly spine. Row b, lake fish: the switch for the"
            " pelvis is missing, with a gap in the line, and the fish has no belly spine. Row c, lake fish with the"
            " switch put back beside a gene Pitx1: the fish has a belly spine again.")
def switches(c):
    c.view(0, W, 0, H)
    row(c, 2.8, "a", "sea fish", True)
    c.text((0.55, 2.55), "pelvis", pos="center", color="accent")
    c.text((1.45, 2.55), "face", pos="center", color="mutedtext")
    row(c, 1.72, "b", "lake fish", False, belly=False)
    c.text((0.55, 1.5), "deleted", pos="center", color="mutedtext")
    row(c, 0.62, "c", "lake fish, switch put back", False, back=True)
