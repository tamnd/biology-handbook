---
title: Reading a binding table
---

Bacteria have a protein with the short name MnmG. It works on small RNA molecules, and it can do so only when it holds a yellow helper, FAD, which cells make from a vitamin. How tightly does MnmG hold it? In 2025 Laila Maes and co-workers measured this, and all the readings are open [@maes2025; @maresmejia2025]. So you can find the number yourself.

## A light that goes down

FAD glows green when blue light falls on it. In the pocket of MnmG it glows less. So the light tells how much of it is bound, as the colour did for myoglobin. Each tube held \qty{5}{µmol/L} of FAD at \qty{25}{°C} and pH 7.5, and the amount of MnmG rose from tube to tube. The protein MnmE, a partner of MnmG, was there too. The authors made the row three times. Here are the means of the three. Two more rows, at 0.345 and 0.69, are only in the data folder.

| Total MnmG (\unit{µmol/L}) | Light (units of the machine) |
| --- | --- |
| 0.17 | 75.35 |
| 1.38 | 73.80 |
| 2.76 | 71.59 |
| 5.52 | 67.20 |
| 11.0 | 59.15 |
| 15.8 | 54.22 |
| 22.6 | 49.21 |
| 33.1 | 44.79 |
| 51.2 | 41.00 |
| 76.8 | 39.81 |
| 111 | 40.23 |
| 167 | 40.40 |

The light falls from about 75 to about 40 and stays there. So you know both ends, and the half point lies where the light is half way down.

::: lab lab:m1-08-read-a-curve (Read a dissociation constant from a table) {kind=data data=fad-binding minutes=50}
*Question.* What is the dissociation constant of MnmG and FAD under these conditions? And does a protein with one pocket explain the whole table?

*Your prediction.* Between which two rows does the half point lie? Is $K_\mathrm{d}$ larger or smaller than the total protein at that point?

*Work.*

1. Take 75.35 as the light with all FAD free, and 39.81, the lowest value, as the light with all FAD bound. Calculate the light half way between.
2. Draw the light against the total protein. Use paper on which each step to the right is a factor of ten, or a spreadsheet.
3. Read the total protein at the half point from your drawing.
4. Half of the FAD is bound there. Subtract this bound protein, \qty{2.5}{µmol/L}, to get the free protein. That is your $K_\mathrm{d}$.
5. Now test the picture of one pocket. For your $K_\mathrm{d}$, calculate with the exact equation the share that should be bound at 2.76 and at \qty{33.1}{µmol/L} of total protein. Turn both into light and compare with the table.
6. Open the full table in the data folder, take the three rows of readings one at a time, and find three half points. How far apart are they?

*What could be wrong.* Some of the protein may not work. The two ends of the curve come from single rows. And the formula holds for one kind of pocket that does not change when other proteins come near.

*Next.* The data folder has three more sets. Work out set B in @exr:m1-08-set-b.
:::

## What we find, and what the paper says

@fig:m1-08-read-a-curve shows the points of the table. The half way light is $(75.35 + 39.81)/2 = 57.58$, and the drawing gives a total protein of about \qty{12.4}{µmol/L}. Subtract 2.5, and the constant is about \qty{10}{µmol/L}. A computer fit of the exact equation gives 10.5 ± 1.4.

::: figure fig:m1-08-read-a-curve {fig=m1-08-read-a-curve width=1 alt="Light, 35 to 80, against total MnmG, 0.1 to 200 micromoles in a litre on an axis in tens. Fourteen dots stay near 75, fall between 3 and 40, and end near 40. A dashed line at 57.6 meets them at 12.4. A curve for one pocket passes the same half point but falls less steeply."}
The light of FAD as MnmG is added, from the data of Mares-Mejía and co-workers [@maresmejia2025]. Dots are means of three readings, and bars go from the lowest to the highest. The curve is calculated for one pocket with \qty{10}{µmol/L}. It is no fit.
:::

The paper gives 14 ± 2 for this set. If we use the short formula with the total protein, we get 13.7, close to the printed value. The paper says that the exact equation was used, and we cannot tell which step makes the difference. The order of the four sets stays the same. But without the open data nobody could ask.

Does one pocket explain the table? At the left of the figure the dots lie above the curve, so less is bound than one pocket predicts. At the right more is bound.

::: example ex:m1-08-too-steep (Steeper than one pocket)
How fast do the points go from 10 to 90 percent bound? The light falls by $75.35 - 39.81 = 35.54$ in all.

*In the table.* Ten percent is a light of $75.35 - 3.55 = 71.8$, close to the row at 2.76, which the drawing puts at about \qty{2.6}{µmol/L}. Ninety percent is $39.81 + 3.55 = 43.36$, which lies near \qty{39}{µmol/L}. The factor is $39/2.6 = 15$.

*For one pocket* with a constant of 10 and 5 of FAD, use free plus bound. At 10 percent the total is $10/9 + 0.5 = 1.61$. At 90 percent it is $90 + 4.5 = 94.5$. The factor is $94.5/1.61 = 59$.
:::

So the half point is well measured, and the simple picture behind it is not complete. Something else changes as the protein rises. MnmG works in pairs, and with MnmE it forms groups of four or of six [@maes2025], so one good guess is that such groups form more easily at higher concentration and hold FAD better. This table cannot tell. A number with a small error can still rest on a model that is too simple. So always draw the points.

## How often do the controls miss?

Inga Jarmoskaite and co-workers read 100 studies that give dissociation constants of proteins with RNA [@jarmoskaite2020]. Of these, 70 did not say that they had varied the time of waiting, and only 5 had varied the amount of the watched partner. A missing control does not mean a wrong number. But a small printed error does not show that the number is safe.

The authors also name a pair that needed more than 100 hours to come to balance. Read too early, it had looked a thousand times weaker than it is. So when you read a $K_\mathrm{d}$, ask four things: at which temperature and pH, after how long, with how much of the watched partner, and where are the points?

::: check chk:m1-08-both-ends
Suppose that the authors had stopped at \qty{11}{µmol/L} of MnmG. Why could you not read $K_\mathrm{d}$ from the table then?
:::

::: check chk:m1-08-waiting
A paper gives $K_\mathrm{d} = \qty{5}{pmol/L}$ and says that each tube stood for ten minutes. Which further number do you need to judge this? Which way would a mistake go?
:::
