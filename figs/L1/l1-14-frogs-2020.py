"""L1, Chapter 14, fig:l1-14-frogs-2020. The risk of death for one crossing of a road in Maine in four springs (LeClair and co-workers, 2021)."""

from _l1_14 import CODE, frame, slab, w, words  # noqa: F401
from bhb.figlib import figure, tint

FROGS = [(2018, 15.8, 9.5, 24.9), (2019, 28.3, 22.7, 34.7), (2020, 8.8, 7.4, 10.5), (2021, 19.4, 17.3, 21.7)]
SALAMANDERS = [(2018, 18.8), (2019, 11.1), (2020, 5.5), (2021, 5.3)]
OFF = 0.1                # years to each side, so that the marks of one spring stand side by side


@figure("l1-14-frogs-2020", size=(w(0.9), 2.7), aspect="free",
        alt="A plot of the risk of death for one crossing of a road, in percent, for the springs of 2018, 2019, "
            "2020 and 2021. For frogs the dots stand at 15.8, 28.3, 8.8 and 19.4 percent, each with a bar for the"
            " uncertainty. For salamanders the dots stand at 18.8, 11.1, 5.5 and 5.3 percent. A pale band marks "
            "the spring of 2020 with the words less traffic.")
def frogs_2020(c):
    slab(c, 2019.62, 2020.38, 0, 38, tint("ink", 0.88), edge=None)
    frame(c, (2017.4, 2022.1), (0, 38), "spring", "risk of death for one crossing (percent)", xticks=(2018, 2019, 2020, 2021),
          yticks=(0, 10, 20, 30), xticklabels=("2018", "2019", "2020", "2021"))
    for year, risk, lo, hi in FROGS:
        x = year - OFF
        c.segment((x, lo), (x, hi), color="accent", width=1.2)
        for y in (lo, hi):
            c.segment((x - 0.05, y), (x + 0.05, y), color="accent", width=1.2)
        c.point((x, risk), color="accent", r=2.8)
    for year, risk in SALAMANDERS:
        c.point((year + OFF, risk), color="ink", hollow=True, r=2.8)
    words(c, 2020.9, 19.4, "frogs", color="accent", pos="right", gap=6)
    words(c, 2021.1, 5.3, "salamanders", pos="right", gap=6)
    words(c, 2020, 34.5, "less traffic")
