---
title: Seven tubes of sugar
---

Hold the thinnest of the seven tubes against the light. It has \qty{5.2}{mmol/L} of cane sugar, less than half a teaspoon in a litre. The enzyme in it cuts slowly, because it waits for the next sugar most of the time. In the thickest tube, with \qty{333}{mmol/L}, sugar is everywhere, and the enzyme cuts as fast as it can.

Sugar water turns the plane of polarised light, and cut sugar turns it the other way. So Michaelis and Menten read the rate as an angle: thousandths of a degree in one minute, or millidegrees per minute. We use this unit in the whole chapter. Volume M1 tells the experiment itself.

| Sugar, mmol/L | 5.2 | 10.4 | 20.8 | 41.6 | 83.3 | 167 | 333 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Rate, millidegrees per minute | 8.7 | 14.7 | 21.1 | 26.7 | 32.4 | 36.4 | 36.4 |

## A law with two blanks

Chapter 6, Binding and enzymes, builds the law from the steps of the enzyme. In words: the rate is the top speed times the share of the enzyme that holds a sugar. In letters, with $v$ for the rate and $s$ for the sugar,

$$ v = V_\mathrm{max}\,\frac{s}{K_\mathrm{M} + s}. $$ {#eq:f5-14-rate}

This is the [[michaelis-menten-equation>]]. The [[model-parameter|parameters]] are $V_\mathrm{max}$, the top speed, and $K_\mathrm{M}$, the [[michaelis-constant>]]: the sugar at which the rate is half of the top speed. Check it: with $s = K_\mathrm{M}$ the fraction is $1/2$.

The law fixes the *shape*. The two parameters say how high and how far to the right.

## Three guesses

Now guess. Three students look at the table and choose three pairs.

- Student A: "The curve goes up to 36, and half of 36 is reached near 10." So $V_\mathrm{max} = 36$ and $K_\mathrm{M} = 10$.
- Student B: "It is still climbing a little at the end." So 40 and 20.
- Student C: "It has far to go." So 45 and 30.

Put each pair into @eq:f5-14-rate and work out the rate for each tube. For student B and the tube with 20.8, the model gives $40 \times 20.8/40.8 = 20.4$. The tube gave 21.1. The *gap* is the measured rate minus the rate of the model, here $21.1 - 20.4 = 0.7$. Do this for all tubes:

| Sugar | Measured | Gap of A (36, 10) | Gap of B (40, 20) | Gap of C (45, 30) |
| --- | --- | --- | --- | --- |
| 5.2 | 8.7 | −3.7 | 0.4 | 2.0 |
| 10.4 | 14.7 | −3.7 | 1.0 | 3.1 |
| 20.8 | 21.1 | −3.2 | 0.7 | 2.7 |
| 41.6 | 26.7 | −2.4 | −0.4 | 0.5 |
| 83.3 | 32.4 | 0.2 | 0.1 | −0.7 |
| 167 | 36.4 | 2.4 | 0.6 | −1.8 |
| 333 | 36.4 | 1.4 | −1.4 | −4.9 |
| **Sum of squares** | | **51** | **4.1** | **49** |

B looks best. But you want one number for each curve, so that a stranger, or a machine, comes to the same verdict. Adding the gaps does not work. For C they add up to only 0.9, because its large gaps up and down cancel.

So square each gap first, and then add. A square is never negative, and a gap of 4 costs sixteen times as much as a gap of 1. Volume F4 does the same for a straight line, under the name [[least-squares>|least squares]]. We call the sum the *misfit*, $M$:

<!-- bhb:allow U002 the gaps are written as words -->
$$ M = (\text{gap}_1)^2 + (\text{gap}_2)^2 + \dots + (\text{gap}_7)^2 . $$ {#eq:f5-14-misfit}

The misfit has a unit, the square of the unit of the data. And it is zero only for a curve that runs through each point.

::: definition def:f5-14-model-fitting (Model fitting) {lean="none: a name for a way of working with data, with no statement to prove"}
**Model fitting** is the search for the parameters of a given model with which it comes nearest to given data. The model says which curves are allowed. A measure such as the misfit says what "nearest" means.
:::

So a fit needs three things: data, a model and a measure of distance. Change one of them and the best numbers change.

## The loop

Every fit in this chapter, by hand or by machine, is one loop (@fig:f5-14-fit-loop).

::: mechanism mech:f5-14-fit-loop (The loop of a fit)
1. Guess the parameters and draw the curve.
2. Measure the gap at each point.
3. Square the gaps and add them: the misfit.
4. Change the parameters a little. Keep the change if the misfit falls, and go back to step 2. Stop when no small change helps.

::: figure fig:f5-14-fit-loop {fig=f5-14-fit-loop width=1 alt="Four copies of a graph with the same seven dots. In the first a dashed curve runs too high at the left and too low at the right. In the second upright bars join each dot to the curve. In the third squares stand on the bars. In the fourth a new curve runs through the dots, and the squares are tiny."}
The four steps for the tubes of 1913, from the guess of student A to the best curve. The sugar is on a logarithmic axis, so that the thin tubes do not crowd, and the rate axis starts at 4. Data from [@michaelis1913].
:::
:::

The loop never asks whether the model is right. It finds the best curve of the family that you allow. From the wrong family it returns the least bad member, with the same calm face.

::: check chk:f5-14-one-gap
For the tube with \qty{41.6}{mmol/L}, work out the rates of students A and C and check the two gaps in the table.
:::

::: check chk:f5-14-exact-curve
A friend draws a curve that passes through all seven points exactly, with seven parameters. Its misfit is zero. Is it a better fit? What would you ask it to do?
:::
