"""M2, Chapter 6, fig:m2-06-oxygen-uptake. The oxygen that minced pigeon muscle took up, without and with a little citrate.

The numbers are those of Krebs and Johnson (1937), as Nelson and Cox print them: 460 mg of muscle in 3 mL at 40 °C, and 0.15 mL of
citrate of 0.02 mol/L. Burning 3 micromoles of citrate needs 13.5 micromoles of oxygen, about 302 microlitres at 0 °C."""

from bhb.figlib import figure

T = [0, 30, 60, 90, 150]
WITHOUT = [0, 645, 1055, 1132, 1187]
WITH = [0, 682, 1520, 1938, 2080]
BURN = 0.15 * 0.02 * 1000 * 4.5 * 22.4


@figure(
    "m2-06-oxygen-uptake",
    size=(4.6, 3.0),
    aspect="auto",
    alt=(
        "Oxygen taken up, in microlitres from 0 to 2,000, against the time from 0 to 150 minutes. The lower curve, without"
        " citrate, rises to 1,055 at 60 minutes and then hardly more, to 1,187. The upper curve, with a little citrate, goes on to"
        " 1,520 at 60, 1,938 at 90 and 2,080 at 150 minutes. A dashed line a little over the lower curve ends at 1,489: so much"
        " would be used if the citrate were burned once."
    ))
def uptake(c):
    c.axes(0, 150, 0, 2100, "", "", xticks=[30, 60, 90, 120, 150], yticks=())
    for v, words in ((500, "500"), (1000, "1,000"), (1500, "1,500"), (2000, "2,000")):
        c.tick((0, v), (1, 0))
        c.text((-3, v), words, pos="left", size="footnotesize", gap=0)
    c.polyline(list(zip(T, WITH, strict=True)), color="accent", width=1.6)
    c.polyline(list(zip(T, WITHOUT, strict=True)), color="ink", width=1.6)
    c.points(list(zip(T[1:], WITH[1:], strict=True)), color="accent", r=2.2)
    c.points(list(zip(T[1:], WITHOUT[1:], strict=True)), color="ink", r=2.2)
    c.path([(150, 1187), (150, 1187 + BURN)], color="muted", width=1.0, dash="dashed")
    c.text((112, 2130), "with a little citrate", color="accent", pos="above")
    c.text((112, 1060), "without", pos="below")
    c.text((147, 1360), "one burning of the citrate", pos="left", color="muted")
    c.text((75, -330), "time in minutes")
    c.text((0, 2330), "oxygen in microlitres", pos="right", gap=0)
