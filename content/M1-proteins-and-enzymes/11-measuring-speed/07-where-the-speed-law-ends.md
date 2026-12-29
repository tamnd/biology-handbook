---
title: Where the law ends
---

Go back to the last flask of the second experiment. It held \qty{770}{mmol/L} of sucrose. That is $0.770 \times 342 = 263$ grams in each litre, a thin syrup. Its rate was 0.0630, and the flask with half as much sugar had 0.0750. The curve of the law never comes down. So here it is not the constants that are wrong, but the law.

The law was built on a few assumptions, and each of them can break. When a point leaves the curve, look for the one that broke.

## The solution is no longer water

The law takes it that adding substrate changes only the substrate. In a syrup that is not so. Molecules drift more slowly, and there is less water, which the enzyme needs to cut the sugar. Michaelis and Menten saw the same fall in more than one experiment. They drew their conclusions only from the thinner solutions, and said so. In other enzymes a second substrate molecule sits down in a wrong place and blocks the first. The curve falls then too, for another reason. The plot does not tell you which.

## Products are there

The law as we derived it has no products. In a first rate that is true. In a cell it is not: the products of an enzyme are there all the time. They can sit in the active site, as glucose and fructose did in @ev:m1-11-products-in-the-way. They can also go back to the substrate. When the reaction is at rest, the rate forward equals the rate back, and the net rate is zero, however much substrate is left (Chapter 10, How enzymes speed up reactions). Then @eq:m1-11-rate-law is far from the truth.

## The enzyme is not scarce

If there is as much enzyme as substrate, the enzyme itself uses up what it needs.

::: example ex:m1-11-as-much-enzyme (As much enzyme as substrate)
Take \qty{20}{µmol/L} of enzyme, \qty{20}{µmol/L} of substrate and a $K_\mathrm{M}$ of \qty{20}{µmol/L}. The law says that half of the enzyme is busy.

*Count again.* Let $x$ be the complex. Then $20 - x$ of the enzyme is free, and only $20 - x$ of the substrate. In the steady state $(20 - x)(20 - x) = 20x$.

*Try values.* At $x = 7.6$ the left side is $12.4 \times 12.4 = 154$ and the right side is $20 \times 7.6 = 152$. That is close enough.

*Read it.* The busy share is $7.6/20 = 0.38$, and not 0.5. The law is too high by about a third, because it takes all of the substrate as free.
:::

With a thousand times less enzyme the mistake disappears. In a test tube you can choose that. In a cell you take what is there.

## The enzyme changes its hold

Some enzymes have several active sites that influence each other, as the four haems of haemoglobin do (Chapter 9, Haemoglobin takes turns). Their curve is S-shaped: it begins flat, turns up, and then levels off. A hyperbola does not fit, and "half speed" is then only a point on a curve and no longer a ratio of rate constants. Chapter 15, Switching enzymes on and off, shows what a cell does with such a curve.

## There is only one enzyme

After @est:m1-11-enzyme-in-the-flask, a litre of the solution of 1913 held about $1.6 \times 10^{-8} \times \const{N_A} = 10^{16}$ enzyme molecules. A rate is an average over all of them. What does one molecule do?

Brian English and co-workers held single molecules of an enzyme, β-galactosidase, in place under a microscope. They gave it a substrate whose product glows, and counted the flashes one after the other. There was no steady beat. At high substrate the enzyme worked in bursts, with quiet times between them. It seems to flicker between forms that are faster and slower. Yet the average rate of one molecule, taken over a long time, followed the Michaelis-Menten equation [@english2006].

So the law is a statement about an average. It does not tell you when the next round will begin.
