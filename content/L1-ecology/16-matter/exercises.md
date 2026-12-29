---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Draw the pool and its arrows first. Problems that say "made-up numbers" are examples. The others use numbers from the sources of this chapter.

::: exercise exr:l1-16-fish-tank {level=1 kind=computation}
A fish tank holds 120 litres. A slow tap brings 6 litres an hour, and as much runs over the edge. These are made-up numbers.

1. How long does the water stay on average?
2. All the water is stained red. How many litres of red water are left after 1, 2, 3 and 4 hours, if the tank is well mixed?
3. The tap is opened to 12 litres an hour. What is the residence time now?
4. A second tank gets 6 litres an hour and has no way out. Why does the rule fail there?
:::

::: exercise exr:l1-16-pool-or-flow {level=1 kind=context}
Say for each item whether it is the size of a pool or a flow, and between which places it moves.

1. The leaves that fall in one autumn on one hectare.
2. The dead leaves that lie on the ground in January.
3. Rain, in millimetres a month.
4. The nitrate in a field on the day of sowing.
5. The carbon dioxide that a sleeping buffalo breathes out in one night.
:::

::: exercise exr:l1-16-sea-surface {level=1 kind=computation}
Use the numbers in @fig:l1-16-carbon-pools.

1. Work out the residence time of carbon in the surface of the sea.
2. Show for the soil that as much comes in as goes out, and work out its residence time.
3. Which share of the carbon of all five pools is in plants?
:::

::: exercise exr:l1-16-which-microbe {level=1 kind=context}
Name the step of the path of nitrogen for each scene, and say whether it needs air.

1. A gardener finds pink nodules on the roots of a bean.
2. The filter of an aquarium turns ammonium into nitrate.
3. A flooded field loses its nitrate within a week.
4. A heap of wet leaves smells of ammonia.
:::

::: exercise exr:l1-16-read-the-wave {level=1 kind=data}
Look at @fig:l1-16-mauna-loa and at the table of the lab.

1. In which month of 2025 was the value highest, and in which lowest?
2. A newspaper writes in September: "Carbon dioxide has fallen by 6 since May. The turn has come." What is wrong?
3. Which two numbers should the newspaper compare?
:::

::: exercise exr:l1-16-rice-ledger {level=2 kind=computation}
A field gives 5,000 kg of rice grain on each hectare. The grain holds 1.2 percent nitrogen. The straw stays on the field. These are made-up numbers, near those of real fields.

1. How much nitrogen leaves with the grain?
2. Free microbes bring 22 kg. How much has to come from elsewhere if the soil is to keep its store?
3. The farmer gives 100 kg of nitrogen as fertilizer, and the soil neither gains nor loses. How much nitrogen went into the air and the water?
:::

::: exercise exr:l1-16-shrinking-uptake {level=2 kind=computation}
In @est:l1-16-extra-carbon the uptake stayed at 5.6 billion tonnes a year. Suppose now that it follows the extra: each year sea and land take $5.6/307$ of the extra that is still there.

1. Fill in a table for the first four years after all release has stopped.
2. After how many years is half of the extra gone in this model?
3. The surface of the sea fills up with carbon and passes it down only slowly. Does this make the true time longer or shorter than in the model?
:::

::: exercise exr:l1-16-one-high-day {level=2 kind=data}
Chlorophyll in Lake 304, in millionths of a gram for each litre, on eight days of each summer (June to September), read by hand from a graph in [@schindler1974]:

| Summer | Values |
| --- | --- |
| 1972, with phosphorus | 12, 7, 12, 12, 20, 31, 115, 39 |
| 1973, without phosphorus | 16, 16, 5, 6, 7, 9, 11, 9 |

1. Calculate the mean and the median of each summer.
2. By what factor did each of the two fall?
3. Which one would you print in a report, and what would you say beside it?
:::

::: exercise exr:l1-16-pond-phosphorus {level=2 kind=estimation}
A village pond gets 12 kg of phosphorus a year from a drain and 3 kg from a ditch. Its outlet carries 5 kg away. The water with its algae holds 1.5 kg. These are made-up numbers.

1. The amount in the water stays the same from year to year. Where does the rest go, and how much is it each year?
2. How long does an atom of phosphorus stay in the water, on average?
3. The village takes out algae with 0.5 kg of phosphorus. After how many days have the drain and the ditch brought as much again?
4. The drain is closed. By what factor does the inflow fall? Name one flow that is not in the list and that could keep the pond green.
:::

::: exercise exr:l1-16-nitrogen-of-the-sky {level=2 kind=estimation}
The air holds about $3.9 \times 10^{18}$ kg of nitrogen, and 413 million tonnes a year are fixed.

1. What is the residence time of nitrogen in the air?
2. How large a part of the store do people take out in 100 years, with 210 million tonnes a year?
3. So the store will not run out. Why is the doubled flow a problem all the same?
:::

::: exercise exr:l1-16-beetle-plan {level=2 kind=context}
You advise a research farm. Its question is whether beetles change how fast the carbon of dung leaves the grass. Write a plan on paper only. The people of the farm do the work with their own rules for safety.

1. Name two groups of pats that differ in one thing.
2. How do you keep beetles out without changing the light, the rain and the air at the pat?
3. How many pats would you ask for in each group, and how do you decide which pat gets which treatment?
4. What do you measure, and when?
:::

::: exercise exr:l1-16-two-readings {level=2 kind=context}
Read again what is argued about Lake 227 in @sec:a-lake-cut-in-two.

1. Write down one fact that both sides accept.
2. What does each side say about the gas nitrogen that microbes fix in the lake?
3. A town by a lake can pay for a plant that removes phosphorus, or for a dearer one that removes nitrogen too. The river below the lake reaches a shallow bay of the sea after 30 km. What would you advise, and what would you measure first?
:::

::: exercise exr:l1-16-mean-of-stays {level=3 kind=derivation}
In a well-mixed pond, each drop has the chance $p$ to leave on each day.

1. Show that the share of drops that is left after $n$ days is $(1-p)^n$.
2. Add up the shares for all days, beginning with day 0. Show that the sum is $1/p$, and explain why this sum is the mean stay in days.
3. Compare with @eq:l1-16-tau for the pond of this chapter.
4. After how many days is half of the water gone? Why is this less than the mean stay?
:::

::: exercise exr:l1-16-bend-in-the-line {level=3 kind=data}
Open the yearly means of the data set `mauna-loa-co2` for 1960 to 2025 in a spreadsheet or in Python.

1. Fit one straight line to all 66 years. What does it forecast for 2035?
2. Draw the differences between the data and the line. Which shape do you see, and what does it say about the line?
3. Fit a line to 2015 to 2025 only and forecast 2035 again.
4. Suppose that the amount above 280 grows by a constant rate. Use 1960 and 2025 to find the rate, and forecast 2035 a third time.
5. The three forecasts differ. Which would you trust most for 2035, and what could prove it wrong?
:::

::: exercise exr:l1-16-six-ponds {level=3 kind=context}
You have twelve small ponds that people dug for tests, all fed by the same stream. Plan a test that asks whether phosphorus, nitrogen or both turn a pond green.

1. Name the groups and the number of ponds in each.
2. Say how chance enters the plan, and what Lake 226 lacked.
3. What do you measure, how often and for how long?
4. Write down what the phosphorus side and the "both" side of the quarrel must each predict.
5. Which harm to the stream below must the plan prevent, and how?
:::
