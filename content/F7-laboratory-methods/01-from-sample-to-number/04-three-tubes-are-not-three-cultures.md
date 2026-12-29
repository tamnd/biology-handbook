---
title: Three tubes are not three cultures
---

Here are two graphs of the same yeast at 25 °C. In one of them the three dots sit on top of each other. In the other they lie far apart. Both were drawn by honest people, and below each stands: n = 3.

## One table, two graphs

Behind both graphs in @fig:f7-01-same-data is one table of made-up numbers, X divided by Pgk1. Somebody read the extract of each culture three times, on three lanes.

| Culture | First reading | Second | Third | Mean |
| --- | --- | --- | --- | --- |
| 25 °C, first | 1.00 | 0.98 | 1.02 | 1.00 |
| 25 °C, second | 0.80 | 0.79 | 0.81 | 0.80 |
| 25 °C, third | 1.20 | 1.22 | 1.18 | 1.20 |
| 37 °C, first | 2.68 | 2.73 | 2.69 | 2.70 |
| 37 °C, second | 3.42 | 3.36 | 3.42 | 3.40 |
| 37 °C, third | 2.90 | 2.94 | 2.86 | 2.90 |

Read *along* a row. The values hardly differ: 1.00, 0.98, 1.02. This spread comes from the last steps, the drop and the lane and the camera. Now read *down* a column. The values differ by a fifth and more. This spread comes from the yeast: three flasks are never alike.

::: figure fig:f7-01-same-data {fig=f7-01-same-data width=1 alt="Two graphs with the same vertical axis, X divided by Pgk1 from 0 to 4. Panel a, one flask read three times: three points close together at 1.0 for 25 degrees and three at 2.7 for 37 degrees, with very short bars. Panel b, three flasks: points at 1.0, 0.8 and 1.2, and at 2.7, 3.4 and 2.9, with bars of 0.20 and 0.36."}
Two graphs from one table, each with n = 3 below it. (a) The first flask of each kind, read three times. (b) Three flasks of each kind, each point the mean of its readings. The bars are standard deviations. Example with made-up numbers.
:::

Graph (a) looks better, and it says less. Its bars answer "how well can I read this one extract?" The poster speaks of yeast, and only the bars of (b) answer "how much do flasks of yeast differ?"

Chapter 4 of Volume F4 gave the rule. The [[experimental-unit]] is what gets its treatment by itself, here the flask. Readings of one flask are technical replicates, and flasks are biological ones. To count readings as if they were flasks is [[pseudoreplication]]. In a short guide for cell biologists it is said still more shortly: "for replicates, n = 1" [@cumming2007].

## What the wrong count does to a bar

::: example ex:f7-01-nine-is-not-nine (Nine readings, and the wrong standard error)
*Example with made-up numbers.* Take the nine readings at 25 °C and forget which flask they came from. Their standard deviation is 0.174. With nine as n the standard error would be $0.174/\sqrt{9} = 0.058$.

Now take the three flasks. The standard deviation of their means is 0.20, and with three as n the standard error is $0.20/\sqrt{3} = 0.115$.

The wrong bar is half as long as the right one. The six extra numbers came from flasks that were already in the table, so they told nothing new about flasks.
:::

Why does the formula not notice? It assumes that each number is a fresh draw, and a second reading of a flask is nearly a copy of the first.

## Nine lanes to spend

You have room for nine lanes at each temperature. Would you take nine flasks, or three flasks with three readings each?

The spread of a mean has two parts here. Chapter 8 of Volume F4 showed that the variance of a mean is the variance divided by the number. The flasks bring one variance, divided by the number of flasks. The readings bring another, divided by the number of all readings.

::: example ex:f7-01-spend-nine-lanes (Flasks or readings?)
*Example with made-up numbers, near those of the table.* Flasks differ with a standard deviation of 0.20, and readings of one flask with 0.02. Calculate the standard error of the mean for three plans.

*Three flasks, one reading each.*
$$ \sqrt{0.20^2/3 + 0.02^2/3} = 0.1160 $$

*Three flasks, three readings each,* so nine lanes:
$$ \sqrt{0.20^2/3 + 0.02^2/9} = 0.1157 $$

*Nine flasks, one reading each,* again nine lanes:
$$ \sqrt{0.20^2/9 + 0.02^2/9} = 0.0670 $$

*Read the answer.* Six more lanes with the same flasks change the third digit. Six more flasks cut the error nearly by half. Repeat the step that brings the spread.
:::

Are readings from one tube useless, then? No. They tell whether your gel is good, and a second reading catches a slip, such as a lane with a bubble. So repeat a reading when you doubt the reading, and take the mean of the readings *before* you count flasks.

## Do it with a jar of rice

::: lab lab:f7-01-rice-and-beans (One jar, three scoops, three counts) {kind=home kit=kitchen adult=false hazard=0 minutes=30 days=1 replicates=3 control="a cup into which a friend has counted a known number of beans, counted by you in the same quick way" people=none organisms=""}
*Question.* You want to know how many beans are in a cup of a mixture. Does the spread come from the scooping or from the counting?

*You need* a jar with a lid, about half a kilogram of rice, 200 dry beans of one kind, a cup, four plates, a watch, paper, and a friend.

1. Put the rice and the beans in the jar, close it and turn it over twenty times.
2. Scoop one level cup onto the first plate. Then scoop the second and the third onto the next two plates.
3. The control is the fourth plate. Your friend counts out some beans, writes the number on a slip and hides it, and mixes the beans with a cup of plain rice.
4. Spread each plate flat. Look at a plate for ten seconds, count the beans as well as you can without touching them, and write the number down.
5. Go round the four plates three times. Your friend writes, and does not tell you your earlier numbers.
6. At the end pick all beans out of each plate and count them slowly. Then open the slip.

*Look at the result.* How far do the three counts of one plate lie apart, and how far the three scoops? Now look at the fourth plate. If your quick counts lie below the slip each time, no repetition would have told you: you miss beans that lie under the rice.

*Why three.* Three scoops and three counts make nine quick counts, and tired eyes count badly.

::: safety
Dry beans are not for eating raw. Keep the plates away from small children, who may put beans in the mouth or the nose. Sweep the floor when you finish, for people slip on beans.
:::
:::

What should you expect? If the scoops hold about 20 beans each, chance by itself lets them differ by four or five beans. The spread of such counts is near the square root of the mean, and you will meet this square root in the next section.

::: check chk:f7-01-what-is-n
A student grows one flask at 25 °C and one at 37 °C. From each they take three samples, open each sample by itself, and run each on two lanes. The legend says: "n = 6". What is n for the sentence "warmth raises X in yeast"? What can the student say with these twelve lanes?
:::

