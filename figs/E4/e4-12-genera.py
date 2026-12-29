"""E4, Chapter 12, fig:e4-12-genera (06-who-ended-and-who-lived.md). The share of the genera of eleven groups that ended with the last
age of the Permian, read from the bars of a graph in payne2012 (data/E4/end-permian-genera)."""

from _e4_12 import table
from bhb.figlib import figure, tint

TINT = {"poor": ("signal", 0.35), "moderate": ("rna", 0.45), "good": ("water", 0.45)}


@figure("e4-12-genera", size=(5.29, 3.6), aspect="auto",
        alt="A bar chart of the share of genera lost in eleven groups at the end of the Permian, from corals with 100 percent to sponges with 71. "
            "The colour of each bar shows how well living members keep their body fluid steady: poorly, moderately or well.")
def genera(c):
    c.view(-68, 113, -2.0, 12.9)
    rows = sorted(table("end-permian-genera", "end-permian-genera.csv"), key=lambda r: -float(r["lost_percent"]))
    for x in (25, 50, 75, 100):
        c.path([(x, 0), (x, 11)], color="light", width=0.6)
    for k, r in enumerate(rows):
        y, v = 10.5 - k, float(r["lost_percent"])
        name = r.get("common") or r["group"]
        c.polygon([(0, y - 0.36), (v, y - 0.36), (v, y + 0.36), (0, y + 0.36)], fill=tint(*TINT[r["buffering"]]), color=TINT[r["buffering"]][0], width=0.6)
        c.text((-1.5, y), "\\strut " + name, pos="left")
        c.text((v - 1.5, y), f"{int(v + 0.5)}", pos="left")
    c.axes(0, 100, 0, 11, xlabel="", ylabel="", xticks=[0, 25, 50, 75, 100], yticks=(), origin=(0, 0), over=0)
    c.text((50, -1.65), "genera lost, percent")
    c.text((-67, 12.3), "\\strut body fluid kept steady:", pos="right")
    for x, key, words in ((2, "poor", "poorly"), (34, "moderate", "moderately"), (76, "good", "well")):
        c.polygon([(x, 12.0), (x + 4, 12.0), (x + 4, 12.6), (x, 12.6)], fill=tint(*TINT[key]), color=TINT[key][0], width=0.6)
        c.text((x + 5, 12.3), "\\strut " + words, pos="right")
