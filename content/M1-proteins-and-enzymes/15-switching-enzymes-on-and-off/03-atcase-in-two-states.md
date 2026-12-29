---
title: Aspartate transcarbamoylase in two states
---

Here are two crystals of one enzyme. The first was grown with nothing in the active sites. The second was grown with a molecule that looks like both substrates of ATCase joined together. Put the two pictures side by side, as in @fig:m1-15-atcase-parts, and the second enzyme is taller. Its two rings have moved apart by about \qty{1.1}{nm} [@kantrowitz2012].

## The whole enzyme moves at once

The movement has three parts. The two rings move away from each other. One ring turns by about 12 degrees against the other. The small chains at the waist turn by about 15 degrees, like levers between the rings [@kantrowitz2012]. In the tense form the active sites are held open too wide to grip aspartate well. In the relaxed form the two halves of each site have closed in, and the side chains that hold the substrates are in place.

You know this pattern from haemoglobin. There are two shapes, *tense* and *relaxed*, and the protein goes back and forth between them without help. The tense shape is the more common one when nothing is bound. The substrate fits the relaxed shape better, so each molecule that binds makes the relaxed shape more common, and this helps the next one to bind. That is the two-state model of Jacques Monod, Jeffries Wyman and Jean-Pierre Changeux, and they had ATCase in mind when they wrote it [@monod1965].

A substrate does not push the enzyme open. The enzyme opens now and then by itself, and the substrate holds it there.

## Counting the two forms

The equilibrium between the forms is described by one number, the ratio of tense to relaxed enzyme. It has the symbol $L$. From the measured change of the enzyme with different molecules bound, the ratios in this table were worked out [@kantrowitz2012].

| Bound to the enzyme | Tense to one relaxed, $L$ |
| --- | --- |
| nothing | 250 |
| carbamoyl phosphate | 7 |
| carbamoyl phosphate and ATP | 2 |
| carbamoyl phosphate and CTP | 35 |

::: example ex:m1-15-share (How much of the enzyme is relaxed?)
Take $L$ tense molecules and one relaxed molecule. Together they are $L + 1$. So the share of the relaxed form is

$$\frac{1}{1 + L}$$

In words: one part out of all the parts.

With nothing bound: $1/251 = 0.004$, or 0.4 %. With carbamoyl phosphate: $1/8 = 0.125$, or 12.5 %. With ATP as well: $1/3 = 0.33$, or 33 %. With CTP in place of ATP: $1/36 = 0.028$, or 2.8 %.

ATP and CTP change the ratio by a factor of 3.5 and 5. That sounds small beside 250. But they act when carbamoyl phosphate has brought $L$ near 1, and there a small push moves a large share.
:::

The same ratio can be written as a free energy, as in F2, Chapter 13. A ratio of 250 at \qty{25}{°C} is a difference of $RT \ln 250 = 0.593 \times 5.52 = 3.3$ kcal/mol, or \qty{13.7}{kJ/mol}. A machine of twelve chains is balanced on a difference as small as this.

::: check chk:m1-15-share-of-ten
A changed ATCase has a ratio of 9 tense to 1 relaxed with nothing bound. What share is relaxed? Would you expect it to need more or less aspartate than the normal enzyme?
:::

## From two forms to a curve

An enzyme with one site and one shape gives the rate curve of Chapter 11, Measuring speed. It rises steeply at first and then bends over. ATCase gives a curve like an S. At low aspartate it hardly rises, then it climbs, then it bends over.

@fig:m1-15-atcase-curves (a) shows what the two-state model says for three of the ratios in the table. We made three assumptions to draw it. There are six equal places for aspartate. The tense form does not hold aspartate at all. The rate is in step with the share of places that are filled. Real ATCase is not as tidy as this, and the curves are not measured ones.

::: figure fig:m1-15-atcase-curves {fig=m1-15-atcase-curves width=1 alt="Two graphs. In a, the rate from 0 to 1 rises with aspartate from 0 to 4 in three S-shaped curves. The left curve is with ATP, the middle one with neither, the right one with CTP. They lie far apart at 0.5 and 1 and come together at 4. In b, four bars show the share of relaxed enzyme: nothing bound 0.4 percent, carbamoyl phosphate 12.5, with ATP 33, with CTP 2.8."}
The two-state model for ATCase. (a) Computed curves for the ratios $L$ = 2, 7 and 35. Aspartate is given in units of its dissociation constant for the relaxed form. (b) The share of the relaxed form before any aspartate has bound, worked out from the measured ratios [@kantrowitz2012].
:::

::: example ex:m1-15-curve-point (Reading the model at two points)
In the model the filled share of the six places, with $\alpha$ for the aspartate in units of its dissociation constant, is

$$Y = \frac{\alpha(1+\alpha)^5}{L + (1+\alpha)^6}$$

*At* $\alpha = 1$. With ATP, $L = 2$: $Y = 32/(2 + 64) = 0.48$. With CTP, $L = 35$: $Y = 32/(35 + 64) = 0.32$.

*At* $\alpha = 4$. With $5^5 = 3125$ and $5^6 = 15{,}625$ the value of $L$ is lost beside the second number: $Y = 4 \times 3125/15{,}660 = 0.80$ with CTP, and 0.80 with ATP too.

So the model gives both facts from the tube. The regulators matter at low aspartate, and much aspartate overcomes the brake.
:::

## What is seen and what is inferred

The two shapes are seen, in many crystals. That CTP and ATP sit at the outer ends of the small chains is seen too. The two-state model is a way to count, and it fits much of what ATCase does.

But one part is still open. The crystals show the small chains with CTP and with ATP, and the differences between them are small. How these small differences reach the rings \qty{6}{nm} away, and add up to a changed ratio, has been argued about for decades [@lipscomb2012].
