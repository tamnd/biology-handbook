"""C1, Chapter 8, fig:chapter-map. The road through the chapter as boxes and arrows, with the section numbers. The
export route is one line of four stops with a fork near the end to the lysosome; the lab, the scales section and the
wrong ideas hang below. No scale."""


from _c1_kit import inches, roadmap
from bhb.figlib import figure


CODE = "C1"


@figure("c1-08-chapter-map", size=(4.7, 2.3),
        alt="A path with five stops along a cell. First a protein made for export, then folding and a quality check, "
            "then the journey to the Golgi with a clock, then packing into a grain and release, and last a fork where "
            "a tagged enzyme turns off towards the lysosome. The lab hangs below the last stop.")
def chapter_map(c):
    inches(c, 4.7, 2.3)
    boxes = {1: (0.5, 1.78, 0.96, r"made for\\export", 1), 2: (1.7, 1.78, 0.96, r"folding and\\checking", 2),
             3: (2.9, 1.78, 0.96, r"the journey,\\the clock", 3), 4: (4.08, 1.78, 0.96, r"packing and\\release", 4),
             5: (4.08, 0.9, 0.96, r"a tag for the\\lysosome", 5), 6: (4.08, 0.25, 0.96, r"the lab", 6),
             7: (2.4, 0.25, 1.1, r"across scales", 7), 8: (0.9, 0.25, 1.1, r"wrong ideas", 8)}
    roadmap(c, boxes, [(1, 2), (2, 3), (3, 4), (4, 5, "dashed")], main=4)
