---
title: Makers and takers in the phase plane
---

Back to the yeast on table sugar. A cell that makes invertase pays for it and gives most of the food away. Now put a second kind of yeast into the same well. It lacks the gene for the enzyme, so it makes none and eats what drifts by. Call the two kinds makers and takers. (The paper says cooperators and cheaters. We use plain words, because a yeast cell has no plan.)

When makers are common there is food for all, and the takers grow faster, because they do not pay. So the share of makers falls. But when makers are few and the culture is thin, the makers catch a little of their own sugar, and the takers get almost nothing. So the share of makers rises. How will it end?

Alvaro Sanchez and Jeff Gore followed such cultures day by day. Plotted against time, the density and the share of makers went up and down with no plain order. Plotted against each other, they turned in spirals [@sanchezgore2013]. The order had been there. It needed the right two axes.

## The plane of the experiment

::: evidence ev:f5-05-yeast-plane (Is there a critical line in a real phase plane?)
*Question.* Does the fate of a mixed culture depend on its density and on its share of makers, as a critical line says?

*Method.* The authors started 60 mixed cultures at many points of the plane and followed them for five days, with a dilution of 667 times each day. They counted the two kinds of cells by the colour of a protein that each kind carried [@sanchezgore2013].

*Control.* Cultures with makers only went through the same days. They came to rest at about $5.96 \times 10^4$ cells in a microlitre.

*Result.* Cultures from one part of the plane died out. Those from the other part turned round and in, to a resting point with $5.78 \times 10^4$ cells in a microlitre and 8.6 percent makers. A line separated the two parts.

*Rules out.* It rules out that the swings of the single cultures were noise. The same turns came again in 60 further cultures that began near the resting point.

*Open.* The plane has two numbers, and a real culture has more, for example the sugar that is left. The takers were made in the laboratory. How often such a balance is found in the wild is another question.
:::

By the count, a mixed culture at rest looks as healthy as a pure one. But more than nine cells in ten are takers.

## A bad day

Is the mixed culture as safe, too? The authors gave cultures at rest one bad day, with a dilution of 32,000 times. All six pure cultures came back. All six mixed cultures died [@sanchezgore2013]. In the plane you see why. The resting point of the mixed culture lies close to the critical line. One push to the left takes it over.

In another test the world became worse for good. The daily dilution went from 667 to 1,739 times. This moves the critical line and the resting point, as the table in @sec:a-critical-size-for-yeast-and-moths showed for pure yeast.

@fig:f5-05-yeast-plane shows two ways to the same end.

::: figure fig:f5-05-yeast-plane {fig=f5-05-yeast-plane width=1 alt="Two panels with density from 0 to 70,000 cells in a microlitre to the right and the share of makers from 0 to 0.9 upwards. All paths start near 60,000 cells and 0.07. Panel a: six paths run left and up. Five end at zero density with a rising share of makers, and one turns at about 13,000 cells and comes back above 40,000. Panel b: six paths run left, turn and all come back to between 38,000 and 55,000 cells."}
Twelve mixed cultures after their world became worse. One dot is one day. All start at the lower right. Thin lines join the days of one culture, to show the order. (a) The dilution goes from 667 to 1,739 times in one step. (b) It goes there in two steps. Density and share were read by us from the vector drawing of Figure S2 [@sanchezgore2013].
:::

After the sudden change, five of six mixed cultures died. After a change in two steps to the same end, all six lived. Only the way differed. The share of makers counts too. After the jump, a culture with 11,400 cells in a microlitre and 0.089 makers died, and one with 12,710 cells and 0.132 makers lived.

How can the way matter? In one jump the state stands at its old place while the critical line moves past it. In two steps the state follows. The takers lose more than the makers, the share of makers rises, and the state has moved up and away from the line before the second step comes. The dots say the same: the share of makers was near 0.07 at the beginning, and on the day before the second step it lies between 0.20 and 0.28.

To know whether a system survives a change, ask where its state is, where the line is, and which of the two moves faster.

What would show that the picture is wrong? Cultures at one point of the plane, far from the line and under one dilution, with different fates again and again.

::: lab lab:f5-05-where-density-stands-still (Where does the density stand still?) {kind=data data=yeast-phase-plane minutes=45}
*Question.* In which part of the yeast plane does the density rise from one day to the next?

*Your prediction.* Will a larger share of makers let a thinner culture grow? Sketch the border that you expect.

*You need.* The table `paths.csv` of the folder, squared paper, a ruler and a pencil.

*Steps.*

1. Take the set `sudden`, days 1 to 4, and leave out the one row with no cells. That leaves 23 rows.
2. Write a plus beside a row if the density of the next day is larger, and a minus if it is smaller.
3. Draw a plane with density from 0 to 30,000 to the right and the share of makers from 0 to 0.35 upwards. Put each sign at its place.
4. Draw with the ruler a line that has all plus signs on its right.
5. *Control.* Do the same with the set `slow`, days 2 to 4. Here the world was milder on these days, with a dilution of 1,333 times. Leave out the three densities above 30,000. The plus signs should reach further to the left.

*What you should see.* We found three plus signs in the sudden set, all of culture 6. Two minus signs lie at a larger density than the first plus, but at a share below 0.1. So the border leans.

*What could be wrong.* Your line is a nullcline of the density, for steps of a day, and not the critical line. And three plus signs from one culture are few.
:::

::: check chk:f5-05-two-close-days
In the sudden set one culture has 13,560 cells in a microlitre with 0.172 makers, and another has 5,880 with 0.169. The first lives and the second dies. What does this say about the critical line at a share of 0.17?
:::
