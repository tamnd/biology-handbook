---
title: Count fronds in a cup
---

You have read a rate from cranes and parakeets. Now measure one. How much does light change the growth rate per head of duckweed?

::: lab lab:l1-06-duckweed (The growth rate of duckweed in bright and in dim light) {kind=home kit=kitchen hazard=1 minutes=60 days=8 replicates=5 people=none organisms="lemna-minor" control="five cups in a dim corner of the same room, with the same water and the same number of fronds at the start" number=35}
*Question.* Does duckweed grow faster for each frond in bright light than in dim light, and by how much?

*Your prediction.* Write down the number of fronds that you expect after eight days in a bright cup that starts with 8, and the number in a dim cup.

::: safety
Use a duckweed that already grows wild near you or that a shop sells as a local species. Never let it go: no frond and no drop of its water goes into a pond, a stream or a street drain. Take plants only from a pond where you are allowed to, with company, from firm ground, and never from water with a green or blue scum. Take a teaspoon of plants and leave the rest. Wash your hands after each count. Keep the cups away from small children and pets. Do not eat the plants.
:::

*You need.* Ten equal cups, tap water that has stood open overnight, a little liquid fertilizer for house plants, a soft brush or a spoon, labels, a pencil and paper, and about 100 fronds.

*Steps.*

1. Mix all the water in one jug with a tenth of the dose of fertilizer that the label gives for house plants. Fill the ten cups to the same height.
2. Put 8 healthy fronds in each cup. Count each frond that you can see as one, also a small one that is still joined to its parent.
3. Number the cups. Draw five numbers out of a hat. These five go to the bright window, but not into hot midday sun. The other five go to a dim corner of the same room.
4. Count the fronds every second day at the same hour, for eight days. Fill up lost water with standing tap water.
5. Within each group, change the places of the cups after each count.

| Cup | Place | Day 0 | Day 2 | Day 4 | Day 6 | Day 8 |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | bright | 8 | 16 | 30 | 58 | 92 |
| 2 | bright | 8 | 16 | 20 | 42 | 69 |
| 3 | bright | 8 | 9 | 11 | 15 | 27 |
| 4 | bright | 8 | 17 | 30 | 51 | 84 |
| 5 | bright | 8 | 13 | 23 | 37 | 69 |
| 6 | dim | 8 | 10 | 13 | 15 | 16 |
| 7 | dim | 8 | 9 | 10 | 10 | 12 |
| 8 | dim | 8 | 8 | 10 | 10 | 12 |
| 9 | dim | 8 | 9 | 11 | 13 | 15 |
| 10 | dim | 8 | 10 | 11 | 13 | 17 |

These are simulated data. A computer drew them with the rates 0.26 and 0.10 per day and with luck for each frond. Nobody has done this lab with our kit yet. Put your own counts in their place.

*Analysis.* For each cup, divide the last count by the first, take the natural logarithm and divide by 8 days. Cup 1 gives $\ln(92/8)/8 = 0.305$ per day. The bright cups give 0.305, 0.269, 0.152, 0.294 and 0.269, with a mean of 0.26 and a standard deviation of 0.06. The dim cups give 0.087, 0.051, 0.051, 0.079 and 0.094, with a mean of 0.07 and a standard deviation of 0.02. The gap is 0.19 per day.

Could luck make such a gap? Write the ten rates on ten cards, shuffle them and deal two groups of five. There are 252 ways to choose five cards from ten. In this table all five bright cups lie above all five dim ones. A gap as large as this in either direction has a chance of $2/252 = 0.008$ if the place does not matter. This is the [[permutation-test]] of Volume F4.

*What could be wrong.*

- *Heat.* The window may be warmer than the corner. Then you have measured light and heat together. Put a thermometer in a cup of each group.
- *Small numbers.* Cup 3 went from 8 to 27 with the same rate in the computer as cup 1. A few slow fronds in the first days did this. That is why you need five cups and not one.
- *Crowding.* When the fronds cover half of the water, they begin to shade each other. Use only the days before that.

*Cleaning.* Pour each cup through a cloth or a coffee filter. Dry the filter with the plants for some days until they are brittle, and put it in the bin. Pour the water onto the soil of a pot plant in the house. Wash the cups with hot water.

*Next.* Keep one bright cup for three more weeks. On which day does its rate begin to fall, and how many fronds are there then?
:::

One rate stood behind all five bright cups, and yet they ended with 27 to 92 fronds. The same luck works on fifteen cranes.

::: check chk:l1-06-pooled-cup
Add the five bright cups together at the start and at the end, and calculate one rate from the sums. Why is it a little higher than the mean of the five rates?
:::

::: check chk:l1-06-hot-window
A friend finds that the bright cups were 6 degrees warmer than the dim ones. What may the friend still conclude, and how should the next run look?
:::
