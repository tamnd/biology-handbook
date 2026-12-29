---
title: Two peaks that touch
---

From far away two people on a bench look like one broad shape. Come nearer, and there is a gap between them. Nobody moved. The blur around each person became narrower than the distance between them.

In a chromatogram two proteins can leave close together, and their hills run into each other. "They are nearly apart" is an opinion. We want a number.

## Distance against width

Two lengths can be read from the chart. One is the distance between the tops. The other is the width of each peak at its base: draw a straight line along each side, where it is steepest, and mark where the two lines meet the ground. For a bell curve this width is four standard deviations.

A distance of 1 mL is a wide valley between peaks of 0.2 mL, and no valley at all between peaks of 3 mL. So divide the one by the other.

::: definition def:f7-06-resolution (Resolution of two peaks) {lean="none: a term of laboratory work"}
The **resolution of two peaks** is the distance between their tops divided by the mean of their widths at the base: $R_\mathrm{s} = 2 (V_2 - V_1)/(w_1 + w_2)$. It has no unit. At $R_\mathrm{s} = 1$ the tops stand one base width apart.
:::

The chemists of the world have agreed to write it so [@ettre1993]. @fig:f7-06-two-peaks shows the two lengths, and below them what three values look like.

::: figure fig:f7-06-two-peaks {fig=f7-06-two-peaks width=1 alt="Above, two bell curves of equal height that overlap a little. An arrow between the tops shows the distance, and a bar under each peak shows its width at the base, between two straight lines along the sides. Below, two equal peaks with their sum as a black line. Resolution 0.5: one broad hill, 16 percent. Resolution 1.0: two hills with a valley, 2.3 percent. Resolution 1.5: a flat floor between two hills, 0.13 percent."}
Above: the two lengths, here with a resolution of 1. Below: three values of the resolution. The black line is what the detector sees. The percentage is the share of each peak on the wrong side of a cut in the middle.
:::

In the first small picture the detector draws *one* hill, with no sign of two. A smooth single peak is therefore no proof of one protein.

::: example ex:f7-06-resolution (A number for two peaks, with made-up values)
Two proteins leave at 10.0 and 10.6 mL. Each peak is 0.8 mL wide at the base.

*The resolution.* $R_\mathrm{s} = 2 \times (10.6 - 10.0)/(0.8 + 0.8) = 0.75$.

*What does a cut in the middle give?* The standard deviation of each peak is $0.8/4 = 0.2$ mL. The cut at 10.3 mL lies 0.3 mL from each top, which is 1.5 standard deviations. The table of the bell curve gives 6.7 percent beyond this point. So each half holds 93.3 percent of the right protein and 6.7 percent of the wrong one.

*Is there a cleaner way?* Take only what comes after 10.6 mL. The first top is 3 standard deviations away, and 0.13 percent of the first protein lies beyond. But you keep only half of the second protein.

*What to keep.* Where you cut decides between purity and yield.
:::

::: check chk:f7-06-resolution-value
Peaks stand at 20 and 23 mL, with base widths of 1.8 and 2.2 mL. Calculate the resolution.
:::

## A longer column

The race of @sec:three-colours-leave-one-by-one gave a hint. Four times as many steps made the gap four times larger and the width only two times larger. For a real column the same follows from one assumption.

::: proposition prop:f7-06-root-of-length (Resolution grows with the root of the length) {lean="none: a statement on sums of independent volumes, with its proof in the text"}
A column consists of $k$ equal sections, one behind the other. The volume that a molecule needs for one section does not depend on what it needed for the others. Then the resolution of two substances on the column is $\sqrt{k}$ times their resolution on one section.
:::

::: proof
For one section let the volume needed by substance 1 have the mean $a_1$ and the variance $s_1^2$, and let $a_2$ and $s_2^2$ be those of substance 2. The variance is the square of the standard deviation.

The volume for the whole column is a sum of $k$ parts. Means always add, so the peaks stand at $k a_1$ and $k a_2$, and the distance is $k (a_2 - a_1)$.

Variances add when the parts are independent, and this is what we assumed. So the variance of substance 1 is $k s_1^2$, and its standard deviation is $\sqrt{k}\, s_1$. The base width is four times that, $4 \sqrt{k}\, s_1$. The same holds for substance 2.

Put this into the definition:

$$R_\mathrm{s} = \frac{2 k (a_2 - a_1)}{4\sqrt{k}\, s_1 + 4\sqrt{k}\, s_2} = \sqrt{k} \cdot \frac{2 (a_2 - a_1)}{4 s_1 + 4 s_2}$$

The fraction on the right is the resolution of one section, and this is the claim.
:::

Now go back to the resolution of 0.75. We want 1.5, twice as much. So the column must be $2^2 = 4$ times as long. The peaks then stand at 40.0 and 42.4 mL, and each is 1.6 mL wide. Check it: $2 \times 2.4/3.2 = 1.5$. The share on the wrong side falls from 6.7 to 0.13 percent.

And the price? The run takes four times as long and needs four times as much buffer. Each peak is twice as wide in volume, so the protein comes out twice as thin. A tenfold resolution would ask for a column a hundred times as long.

There are two other ways. *Smaller beads* put more stops into the same length, but the liquid then finds it harder to pass. *Another reason to stop* moves the tops themselves. Two proteins of the same size may differ in charge, and then a charged column parts what no size column can.

::: pitfall pit:f7-06-rule-has-limits (When the root rule does not hold)
The proof takes a liquid that stays the same. With rising salt a protein sits still for most of the run, so more length helps less. A drop of sample that is too large, or a bed with a crack in it, also makes a peak broad, and no length repairs that.
:::

::: check chk:f7-06-how-long
On a column of 20 cm two peaks have a resolution of 0.6. How long a column of the same kind gives 1.2, and what becomes of a run of 30 minutes?
:::

## Ink on paper, twice

A strip of paper is a flat column. Volume F3 parted the colours of a leaf in this way, in @lab:f3-16-leaf-pigments. A chemist describes a colour by a ratio: how far the colour went, divided by how far the front of the water went. Is this ratio a property of the colour, or of the afternoon on which you measured it?

::: lab lab:f7-06-ink-twice (Does a colour keep its ratio?) {kind=home kit=kitchen adult=false hazard=0 minutes=90 days=1 replicates=5 people=none organisms="" control="one strip with a pencil line and no ink, to see whether the paper or the water brings a colour"}
*Question.* Is the ratio of one colour the same on another strip, on a longer run, and with a thicker spot?

*Your prediction.* For which of the three do you expect a change? Write it down with a reason from the race with small stops.

::: safety
Use felt pens that wash out with water, on an old tray, for ink stains cloth. The liquid is tap water, and nothing is tasted. Cut away from your fingers.
:::

*You need* white coffee filters, scissors, a pencil, a ruler, three glasses, tap water, and one felt pen that washes out. Try a few dark pens first and keep one that gives two clear colours.

*Steps.*

1. Cut 16 strips of the same width, about as wide as your thumb. Draw a pencil line 2 cm from one end of each. Number the strips at the other end.
2. Make three groups of five strips. The *short* group gets a small dot of ink on the line and will run until the water is 4 cm above the line. The *long* group gets the same dot and will run until 8 cm. The *thick* group gets ten dots on the same place, each one dried first, and will run until 8 cm.
3. The last strip gets no ink. It is the control.
4. Draw lots for the order in which the strips run, so that no group has all the warm or all the late runs.
5. Stand each strip in a little water. The pencil line must stay above the water. Take the strip out when the water reaches its mark, and draw a pencil line at the front at once.
6. When it is dry, measure from the start line to the *middle* of the colour that went farthest, and from the start line to the front.

*From the table to an answer.* Calculate the ratio for each strip, and the mean and the standard deviation for each group. Compare the short with the long group first. Is the difference of the means larger than the spread inside the groups? Then compare the long with the thick group. Measure the height of the spots too. After twice the distance, is a spot nearer to two times or to $\sqrt{2} = 1.4$ times as tall?

*What could be wrong.* The front can run on after you took the strip out. Water also dries from the paper while it climbs.

*Cleaning up.* The strips go into the paper waste, and the water into the sink.

*Next.* Does the ratio change with another paper, such as kitchen towel?
:::

A ratio belongs to a colour *and* a paper *and* a liquid. This is why a known sample must run beside an unknown one, on paper and on every column.
