---
title: A table of 1913
---

Cane sugar, *sucrose*, is two small sugars in one: a glucose tied to a fructose. In plain water the tie holds for a long time. Bakers' yeast, *Saccharomyces cerevisiae*, makes an enzyme that cuts it with a molecule of water. Its old name is *invertase*, because the cut inverts something that you can see in an instrument.

Sucrose in water turns the plane of polarised light clockwise. The mixture of glucose and fructose turns it the other way, because fructose turns light strongly anticlockwise. So while the enzyme works, the reading on the dial falls, passes zero and goes on to the other side. The fall is in step with the amount of sugar that has been cut. A chemist can read the state of the flask from a dial and does not have to separate anything (Volume F3, Chapter 5).

Here is one of the time courses of 1913. The flask began with \qty{20.8}{mmol/L} of sucrose at \qty{25}{°C}, in a buffer with a pH of 4.7. The second row says how far the reading had fallen [@michaelis1913].

| Time in minutes | 0 | 1 | 6 | 17 | 27 | 38 | 62 | 95 | 1,440 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Fall in degrees | 0 | 0.025 | 0.177 | 0.394 | 0.537 | 0.727 | 0.877 | 1.023 | 1.178 |

If all the sugar were cut, the fall would be 1.190 degrees. So after a day nearly everything was done. After 38 minutes it was $0.727/1.190 = 61$ percent.

## Which speed is *the* speed?

Look at the first six minutes: 0.177 degrees, which is $0.177/6 = 0.030$ degrees in a minute. From minute 62 to minute 95 the reading fell by 0.146 degrees in 33 minutes, or $0.146/33 = 0.0044$ in a minute. That is one seventh of the first speed. Which number would you print?

The speed falls for more than one reason. The sugar runs out. Its two products pile up. The enzyme may slowly lose its fold. All these mix, and later in the run you cannot tell them apart. At the start you know what is in the flask, because you put it there. So take the [[reaction-rate|rate]] at the start, the *initial rate* or first rate: the slope of the curve in the first minutes, while the points still lie on a line (@fig:m1-11-progress).

::: figure fig:m1-11-progress {fig=m1-11-progress width=1 alt="Two plots of the fall of the reading in degrees against time from 0 to 120 minutes. Left, 333 millimoles of sugar per litre: the points rise to 4 degrees and lie close to a straight line. Right, 20.8 millimoles per litre: the points rise to 0.73 degrees after 38 minutes and then bend over below a dashed line at 1.19 degrees. A straight line follows only the first points."}
Two runs of 1913 with the same amount of enzyme. With much sugar (left) the points stay near a line for two hours, because only a fifth of the sugar has been cut by then. With little sugar (right) the curve bends within half an hour. The straight lines have the first rates that the paper prints. Data from Michaelis and Menten [@michaelis1913].
:::

How long is "the start"? The paper gives 0.0211 degrees in a minute for this run. If you draw your line through the first six minutes you get 0.030, and through the first 27 minutes 0.020. Too short a time gives readings too small to trust, and too long a time measures a tired flask. Michaelis and Menten drew their lines by eye and said so. A common rule today is to stop when a tenth of the substrate is gone, and to take several readings before that.

::: example ex:m1-11-degrees-to-moles (From degrees to moles)
*Step 1. Find the exchange rate.* In the paper, \qty{0.333}{mol/L} of sugar falls by 18.57 degrees when all of it is cut. That is $18.57/0.333 = 55.8$ degrees for one mole in each litre. The other runs give 54 to 57, so take 55.

*Step 2. Divide.* A first rate of 0.0211 degrees in a minute is $0.0211/55 = 0.000384$ moles per litre in a minute.

*Step 3. Read it.* About \qty{0.38}{mmol/L} of sugar is cut in each minute. The flask began with 20.8, so in the first minute under two percent of it goes.
:::

## Stop the clock

The clock of such an experiment is only as good as its stop. The two chemists let each sample run into soda. Invertase works in a weak acid and stops in a base. The soda also hurries up something else. Fresh glucose out of sucrose is in one ring form, and it changes slowly to a mixture of two forms with another rotation. Earlier workers had missed this. Their dial was still moving after the enzyme had stopped, and their speeds were wrong. In soda the change is over within minutes. Michaelis and Menten waited half an hour, read, waited another half hour and read again. If the two readings agreed, the sample was at rest.

A second thing had to be held still. The speed of an enzyme depends on the pH (Chapter 10, How enzymes speed up reactions). A buffer kept it.

## Why the first minutes?

"The products pile up" was a guess so far. Do they matter?

::: evidence ev:m1-11-products-in-the-way (Do the products slow the enzyme?)
*Question.* The splitting of sugar gets slower while it runs. Is that only because sugar runs out, or do glucose and fructose hold the enzyme back?

*Method.* Michaelis and Menten put glucose or fructose into the flask *at the start*, before the enzyme had made any. Each flask had \qty{83.3}{mmol/L} of sucrose and the same enzyme. They followed the fall of the reading as before [@michaelis1913].

*Control.* The same flask with sucrose and no added sugar. In another test they added ethanol at \qty{200}{mmol/L}, to see whether a small molecule in the solution is enough to disturb the enzyme.

*Result.* After 30 minutes the reading had fallen by 1.019 degrees with no added sugar, by 0.808 with added glucose, and by 0.802 with added fructose. Ethanol did not slow the enzyme at all.

*Rules out.* That sugar running out is the whole story, for all flasks began with the same amount of sucrose. It also rules out that any added substance would do it.

*Open.* This test does not show where the products sit. The same shape as half of the substrate suggests that they fill its place. Chapter 14, Blocking an enzyme, takes this up.
:::

So after half an hour a flask without added sugar is also a flask with products in it. The first rate is the one without them.

::: check chk:m1-11-first-rate
A run loses 12 percent of its substrate in the first 2 minutes and 30 percent in the first 8 minutes. Give the two mean rates in percent per minute. Which one is nearer to the first rate?
:::
