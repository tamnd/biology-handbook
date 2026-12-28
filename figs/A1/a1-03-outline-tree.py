"""A1, Chapter 3, fig:a1-03-outline-tree (06-the-tree-of-living-animals.md). An outline tree of the living animals after
laumer2019, with the open places of cannon2016, philippe2019 and kapli2021 drawn as open."""

from _a1_03 import SHADE, say, time_arrow, w
from bhb.figlib import figure

W, H = w(1), 3.55
TIPS = ["sponges", "comb jellies", "placozoans", "jellyfish and corals", r"\textit{Xenoturbella} and acoels", "starfish", "vertebrates",
        "roundworms", "arthropods", "flatworms", "molluscs", "annelids"]
END = 2.30


def y(k):
    return H - 0.16 - 0.291 * k


@figure("a1-03-outline-tree", size=(W, H), aspect="equal",
        alt="A tree on its side with twelve tips at the right and time from left to right. From the top: sponges, comb "
            "jellies, placozoans, jellyfish and corals, Xenoturbella and acoels, starfish, vertebrates, roundworms, "
            "arthropods, flatworms, molluscs, annelids. Sponges, comb jellies and the line to all others leave one shaded "
            "area at the root, marked 1 with a question mark. Xenoturbella and acoels hang on two dashed lines, marked 2 "
            "with a question mark: one goes to the base of the animals with two sides, the other to the line of the "
            "starfish. Brackets: starfish and vertebrates are the deuterostomes, whose line is dashed and marked 3 with a "
            "question mark; roundworms and arthropods are the moulting group; flatworms, molluscs and annelids are the "
            "spiral group.")
def outline_tree(c):
    c.view(0, W, 0, H)
    ink = dict(color="ink", width=1.5)
    dash = dict(color="accent", width=1.5, dash="dashed")
    top, low = y(0) + 0.11, y(3) - 0.02
    c.rounded_rect(0.18, low, 0.66, top, 0.08, color=None, width=0, fill=SHADE)
    say(c, 0.42, (y(1) + y(2)) / 2 - 0.02, "1 ?", color="accent")
    c.segment((0.02, (top + low) / 2), (0.18, (top + low) / 2), **ink)
    for k in (0, 1):
        c.segment((0.66, y(k)), (END, y(k)), **ink)
    y_two = y(7.125)
    stem = y(2.72)
    c.segment((0.66, stem), (0.92, stem), **ink)
    c.path([(END, y(2)), (0.92, y(2)), (0.92, y_two), (1.36, y_two)], **ink)
    c.segment((0.92, y(3)), (END, y(3)), **ink)
    y_deu, y_mou, y_spi = y(5.5), y(7.5), y(10)
    y_pro = (y_mou + y_spi) / 2
    c.segment((1.36, y_two), (1.36, y_deu), **ink)
    c.path([(1.36, y_two), (1.36, y_pro), (1.62, y_pro)], **ink)
    c.path([(1.94, y_mou), (1.62, y_mou), (1.62, y_spi), (1.94, y_spi)], **ink)
    c.path([(END, y(5)), (1.94, y(5)), (1.94, y(6)), (END, y(6))], **ink)
    c.path([(END, y(7)), (1.94, y(7)), (1.94, y(8)), (END, y(8))], **ink)
    c.path([(END, y(9)), (1.94, y(9)), (1.94, y(11)), (END, y(11))], **ink)
    c.segment((1.94, y(10)), (END, y(10)), **ink)
    c.segment((1.36, y_deu), (1.94, y_deu), **dash)
    say(c, 1.65, y_deu - 0.13, "3 ?", color="accent")
    c.path([(1.12, y_two), (1.12, y(4)), (END, y(4))], **dash)
    c.segment((1.70, y(4)), (1.70, y_deu), **dash)
    say(c, 1.42, y(4.72), "2 ?", color="accent")
    for k, n in enumerate(TIPS):
        say(c, END + 0.07, y(k), n, pos="right")
    for a, b, words in ((5, 6, ["deuterostomes"]), (7, 8, ["moulting group"]), (9, 11, ["spiral group"])):
        x = 4.02
        c.path([(x - 0.06, y(a) + 0.09), (x, y(a) + 0.09), (x, y(b) - 0.09), (x - 0.06, y(b) - 0.09)], color="muted", width=1.0)
        say(c, x + 0.08, y((a + b) / 2), words, pos="right")
    time_arrow(c, (0.06, 0.30), (0.98, 0.30), "time", "center", at=(0.52, 0.17))
