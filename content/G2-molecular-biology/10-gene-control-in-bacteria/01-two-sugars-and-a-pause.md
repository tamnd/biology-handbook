---
title: Two sugars and a pause
---

Look at a flask of warm broth with bacteria in it. At first it is clear. Hour after hour it turns cloudy, because each cell scatters a little light, and there are more and more cells. The light that is lost on the way through tells how many cells there are. This measure is the *optical density*, and it has no unit.

In 2011 Ekaterina Mostovenko and co-workers followed such a flask. The cells were *Escherichia coli* K-12, the bacterium of most of this chapter. The water held salts, \qty{0.5}{g/L} of glucose and \qty{1.5}{g/L} of lactose. Lactose is the sugar of milk: one galactose joined to one glucose. @fig:g2-10-two-phases shows the course.

::: figure fig:g2-10-two-phases {fig=g2-10-two-phases width=1 alt="Optical density on an axis in doublings, from 0.1 to 3, against hours from 3 hours before the pause to 4 hours after its start. The line rises straight to 0.6, stays flat for about half an hour in a shaded band, then rises again and ends flat near 2.3. The first rise is marked glucose, the second lactose."}
Growth in two phases on glucose and lactose. The height of the pause, its length and the end of growth are measured values [@mostovenko2011]. The slopes between them are drawn, not measured.
:::

The cloud grew until it stood at about 0.6. Then it stood still, for 20 to 30 minutes. Then it grew again, and it ended near 2.3. The authors measured the glucose too, and it ran out where the pause began [@mostovenko2011]. So the cells ate the glucose first, and lactose only when the glucose was gone.

Monod called this *diauxie*, from two Greek words for double growth. He had seen it with other pairs of sugars, and he learned a rule from them. Some sugars are always eaten first. Others wait [@blaiseau2021; @monod1949].

## Does each sugar pay for its own growth?

If the first rise lives on glucose and the second on lactose, then each should end when its own sugar is used up. That is a claim with numbers in it.

::: example ex:g2-10-yield-per-gram (The growth from each gram)
*First rise.* The cells reach 0.6 on \qty{0.5}{g/L} of glucose: $0.6/0.5 = 1.2$ for each gram in a litre.

*Second rise.* They go from 0.6 to 2.3 on \qty{1.5}{g/L} of lactose: $(2.3 - 0.6)/1.5 = 1.13$ for each gram in a litre.

*What follows.* The two sugars give nearly the same growth from each gram. That fits the picture that each rise ends when its sugar is gone.
:::

## What the cells lack

Lactose is good food, and it was there from the first minute. So why wait? A cell can use lactose only with the right proteins. One is a carrier in the cell membrane that lets lactose in, the *permease* LacY. The other is an enzyme that cuts lactose into its two halves, *beta-galactosidase*, or LacZ. The genes are *lacZ* and *lacY*, in italics, and the proteins LacZ and LacY, upright.

A cell that lives on glucose has hardly any LacZ. During the pause it makes the protein, and only then can it eat. So the pause is the time that new proteins need. We say that the enzyme is *induced*.

Two pictures were possible in 1940. In the first, lactose is a mould: it presses a ready protein into the shape of the enzyme. In the second, the cell knows how to make the enzyme, and lactose only gives the sign to begin. In the second picture there are genes for the enzyme, and something that keeps them shut. The mutants of the next section decide between the two.

First see for yourself that proteins change at the pause. The authors took cells out of the flask at each stage, cut all proteins into pieces and weighed the pieces in a mass spectrometer. The height of the signal tells roughly how much of a protein there was. They did this for 947 proteins, and the whole table is open.

::: lab lab:g2-10-glucose-or-lactose (Glucose or lactose?) {kind=data data=glucose-lactose-diauxie hazard=0 minutes=50}
*Question.* Which proteins become a larger part of the cell after the switch to lactose?

*Your prediction.* RpoB is a part of RNA polymerase, and each cell needs it on any food. LacZ cuts lactose. Draw for each how its share of all protein goes from an hour before the pause to an hour after it.

*Work.* Here are three columns from the first of three runs. Minute 0 is the start of the pause.

| Minute | All 947 proteins ($10^9$) | LacZ ($10^6$) | RpoB ($10^6$) |
| --- | --- | --- | --- |
| -90 | 54.9 | 102 | 344 |
| -30 | 50.1 | 73 | 348 |
| 0 | 41.2 | 91 | 256 |
| 10 | 39.8 | 106 | 251 |
| 20 | 29.2 | 80 | 185 |
| 30 | 33.9 | 174 | 211 |
| 40 | 29.8 | 146 | 200 |
| 60 | 30.8 | 174 | 174 |
| 90 | 28.5 | 180 | 152 |

1. The sum of all signals falls from row to row, because the samples did not hold the same amount of protein. So divide the signal of LacZ and of RpoB by the sum of its row. Give the result in thousandths.
2. Draw both shares against the minute.
3. Take the mean of the first three rows and of the last four rows. By which factor did each share change?
4. Open the full table in the data folder. Look for three more proteins that rise at least twofold in all three runs. Search for each by its number in the database UniProt. What do they do?

*What could be wrong.* The signal is not a count of molecules. Some pieces of a protein fly better than others, and another protein can hide under the same signal. A protein that is there but too weak reads as zero.

*Next.* Do run 3 in @exr:g2-10-run-three.
:::

You should find that LacZ rises about threefold in this run and RpoB hardly at all. The cell has changed what it is made of.

The article gives almost 16-fold for the same enzyme. We could not get that number from the open table, whose three runs give factors of 3.0, 1.7 and 2.2. Other methods find about a thousandfold in growing cells (@sec:glucose-has-the-first-word). A weak signal that never falls to zero makes a large change look small, and this may be part of the reason. So use the table for the *direction* of the change, and not for its size.

::: check chk:g2-10-only-lactose
You move cells from a flask with glucose into a flask with lactose only. Then you move cells from a flask in which they have eaten lactose for ten generations into the same. In which case do you expect a pause?
:::

::: check chk:g2-10-longer-pause
You add a substance that stops all making of protein, at the moment when the glucose runs out. What happens to the second rise? What would you expect if lactose worked as a mould on proteins that are there already?
:::
