---
title: Duckweed in a dish
---

Now it is your turn to have a curve. You need ten small cups, a windowsill and a few green discs from the nearest pond. In Volume F1 you may have watched duckweed double. Here you let it run into its limit.

::: lab lab:f5-04-duckweed (Duckweed with and without a crowd) {kind=home kit=kitchen hazard=1 minutes=20 days=24 replicates=5 control="five cups with the same plants, water and light, thinned back to 5 fronds whenever they reach 20, so that they never get crowded" people=none}
*Question.* Does the growth of each frond fall when the cup fills, and can you read $r$ and $K$ from your own counts?

*Your prediction.* Write down two numbers before you start: how many fronds a crowded cup will hold in the end, and the day on which it holds half of them.

::: safety
Stand on firm ground when you collect, and never reach over deep water. A child goes with an adult. Pond water can hold germs, so cover cuts, wash your hands after each count and keep the cups away from food and from small children. Nothing from the lab is eaten.
:::

*You need.* Ten equal cups 3 to 4 cm wide, such as small yogurt cups or egg cups. A handful of a duckweed that grows near you, or from an aquarium shop. Water from the same pond, poured through a cloth. A spoon, paper and a pen, and a light window without hot midday sun.

*Steps.*

1. Fill the ten cups to the same height, about 3 cm, and mark the level. Number them.
2. Put 5 healthy fronds in each cup. Count each green disc as one frond, also the small ones that still hang on their mother. Decide by lot which five cups are *crowded* and which five are *thinned*.
3. Stand the cups in one row, crowded and thinned in turn. Move each cup one place on at every count, so that all get the same light.
4. Count all fronds on every second day, for 24 days. A photo from above helps when there are many. Do not count white or brown discs. Fill up with clean water to the mark.
5. In a thinned cup write the count first. When it is 20 or more, take fronds out until 5 are left, and write down that you did.

*Analysis.* For each two days take the mean of the five crowded cups at the start and at the end. Divide the change by the mean of the two numbers and by 2 days. This is the growth for each frond per day. Do the same for the thinned cups. Plot it against the mean number of fronds, as in @fig:f5-04-yeast-per-head, and draw a straight line by eye. Read $r$ on the left and $K$ at the level of no growth.

*What could be wrong.* Counts above 100 are easily off by 5, so count twice. Fronds that lie on top of each other hide. A warm week raises $r$ for all cups, and the thinned cups show it. Water that lost its salts slows all fronds, crowded or not. If the thinned cups slow down too, crowding is not the cause.

*Waste.* Do not put the plants or the water back into any pond, stream or aquarium, not even where you found them. Lay the fronds on paper in the sun until they are dry, and put them in the bin. Pour the water on soil or into the toilet.

*Next.* Take the crowded cups at the end and change all their water, with the same number of fronds. If growth starts again, the water was the limit. If it does not, think of light and room.
:::

Nobody has done this lab with our kit yet. So the dots in @fig:f5-04-lab-fit are simulated: a computer let fronds bud at random in ten cups and added a small error to each count. Your dots will scatter in another way, and yours are the ones that count.

::: figure fig:f5-04-lab-fit {fig=f5-04-lab-fit width=1 alt="Two graphs of simulated data. Panel a: mean fronds in a crowded cup against days, 13 dots from 5 at day 0 to about 128 from day 20 on. An S-shaped line levels off at 132, and a dashed line without a limit leaves the graph before day 12. Panel b: growth for each frond per day against the mean number of fronds. Twelve filled dots fall from 0.28 at the left to about zero at 128, along a straight line from 0.31 to zero at 132. Twelve hollow dots, the thinned cups, stay at the left between 0.15 and 0.32."}
Simulated data for the lab, and not a result. (a) The mean of five crowded cups. The full line is the logistic curve with $r = 0.31$ per day and $K = 132$, the dashed line has no limit. (b) Growth for each frond against the number of fronds, in the crowded cups (filled) and in the thinned cups (hollow).
:::

In the simulated cups the straight line gives $r = 0.31$ per day and $K = 132$. We know the true values, because we put them into the computer: 0.33 and 130. So a home lab with ten cups can find both numbers within about 6 percent, if the fronds follow the rule. Whether real fronds do is your question, and the thinned cups answer it. Their dots stay high through all 24 days, because they never have a crowd. Without a limit each crowded cup would have made about 8,500 fronds.

::: check chk:f5-04-thinned-cups
Suppose that your thinned cups slow down in the third week as much as the crowded ones. What do you conclude, and what do you change in the next run?
:::
