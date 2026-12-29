---
title: Half speed and top speed
---

A slice of bread becomes glucose in your blood. Before a meal the blood holds about \qty{5}{mmol/L} of it. After a meal the number climbs for an hour or two. Inside a cell, glucose first gets a phosphate, and two kinds of enzyme can do that. Most cells of the body have a hexokinase that reaches half of its top speed between 0.05 and \qty{0.2}{mmol/L} of glucose. The liver and the pancreas have one that needs about \qty{8}{mmol/L} [@matschinsky2019]. It is called *glucokinase*.

Same reaction, but one number differs by a factor of about eighty. What does the number say?

## The substrate at half speed

::: definition def:m1-11-michaelis-constant (Michaelis constant) {lean="none: a term of biochemistry; what it gives at half speed is the proposition below"}
The **Michaelis constant** $K_\mathrm{M}$ of an enzyme for a substrate is the constant in the [[michaelis-menten-equation|Michaelis-Menten equation]]. It is a concentration, and it is made of the rate constants: $K_\mathrm{M} = (k_{-1} + k_2)/k_1$.
:::

::: proposition prop:m1-11-half-vmax (Half speed at the Michaelis constant)
Let $V_\mathrm{max} > 0$ and $K_\mathrm{M} > 0$, and let the rate be $v = V_\mathrm{max}[\text{S}]/(K_\mathrm{M} + [\text{S}])$. When $[\text{S}] = K_\mathrm{M}$, the rate is $V_\mathrm{max}/2$.
:::

::: proof
Put $K_\mathrm{M}$ in the place of $[\text{S}]$. The rate is $V_\mathrm{max} K_\mathrm{M}/(K_\mathrm{M} + K_\mathrm{M})$. The bottom is $2K_\mathrm{M}$, which is not zero, so $K_\mathrm{M}$ cancels and $V_\mathrm{max}/2$ is left.
:::

So you can read $K_\mathrm{M}$ from a curve: go to half of the top and look down. More points follow from the same formula. Measure the substrate in units of $K_\mathrm{M}$ and call that number $x$. Then the share of the top speed is $x/(1 + x)$.

| Substrate, in units of $K_\mathrm{M}$ | 0.1 | 0.5 | 1 | 3 | 9 | 99 |
| --- | --- | --- | --- | --- | --- | --- |
| Share of the top speed | 0.09 | 0.33 | 0.50 | 0.75 | 0.90 | 0.99 |

To go from 10 percent of the top speed to 90, you need 81 times as much substrate, from one ninth of $K_\mathrm{M}$ to nine times $K_\mathrm{M}$. The curve comes up to its ceiling slowly. If you guess $V_\mathrm{max}$ from the highest point that you measured, you guess too low.

## Two enzymes for one sugar

::: example ex:m1-11-bread (Before and after the bread)
Let the hexokinase have $K_\mathrm{M}$ = \qty{0.1}{mmol/L} and glucokinase \qty{8}{mmol/L}. Put both into test tubes, first with \qty{5}{mmol/L} of glucose and then with 10.

*Hexokinase.* $5/(0.1 + 5) = 0.98$, and $10/(0.1 + 10) = 0.99$. It runs near its top speed both times and does not notice the bread.

*Glucokinase.* $5/(8 + 5) = 0.38$, and $10/(8 + 10) = 0.56$. It works half as fast again after the meal.
:::

@fig:m1-11-two-sugar-enzymes shows what this means in the body. In a brain cell the low $K_\mathrm{M}$ keeps the enzyme working even when glucose is scarce. In the cells of the pancreas that release insulin, the glucokinase works as a sensor: more sugar, more speed [@matschinsky2019]. If you predicted that the low $K_\mathrm{M}$ is the better one, ask: better for what? An enzyme that is always full cannot tell you that there is more sugar.

::: figure fig:m1-11-two-sugar-enzymes {fig=m1-11-two-sugar-enzymes width=0.95 alt="A plot of the share of the top speed against glucose from 0 to 20 millimoles per litre. The curve of hexokinase rises almost straight up and stays near 1. The curve of glucokinase rises slowly, with 0.38 at 5 and 0.56 at 10 millimoles per litre."}
Two enzymes that do the same reaction, calculated with the Michaelis-Menten equation. Hexokinase is full at any glucose of the blood. Glucokinase follows it. The measured curve of glucokinase is a little S-shaped at the left end, which the simple law does not show.
:::

## Is it a binding constant?

It is tempting to read $K_\mathrm{M}$ as a grip: a low number, a tight hold. Look at the formula. The [[dissociation-constant|dissociation constant]] of the complex, $K_\mathrm{d}$, is the ratio of falling apart to coming together, $k_{-1}/k_1$. The Michaelis constant has one more term:

$$ K_\mathrm{M} = \frac{k_{-1} + k_2}{k_1} = K_\mathrm{d} + \frac{k_2}{k_1}. $$ {#eq:m1-11-km-and-kd}

Substrates leave the enzyme in two ways, and $K_\mathrm{M}$ counts both. If the reaction step is slow against the way back, $k_2$ hardly matters and $K_\mathrm{M}$ is close to $K_\mathrm{d}$. That is what Michaelis and Menten assumed. If the reaction step is fast, $K_\mathrm{M}$ is larger, and it can be much larger.

::: example ex:m1-11-peroxidase-grip (Peroxidase holds tighter than it looks)
For peroxidase Chance found a $k_1$ of $1.2 \times 10^{7}$ litres per mole in a second, and the way back is slower than 0.2 in a second [@chance1943].

*The binding constant.* $K_\mathrm{d}$ is at most $0.2/(1.2 \times 10^{7}) = 1.7 \times 10^{-8}$ moles per litre, or \qty{0.017}{µmol/L}.

*The Michaelis constant.* It was 0.44.

*Compare.* $0.44/0.017 = 26$. If you had taken $K_\mathrm{M}$ for the binding constant, you would have been wrong by a factor of 26 or more. Almost every peroxide that sits down on this enzyme reacts and does not leave again.
:::

So $K_\mathrm{M}$ is the substrate at half speed. To know the grip, measure the binding.

## The top speed belongs to the flask

The *maximum rate* $V_\mathrm{max}$ is $k_2 E_0$. It has the enzyme in it. Put in twice as much enzyme, and $V_\mathrm{max}$ doubles. $K_\mathrm{M}$ has only rate constants in it, so it should stay.

The three experiments of 1913 test this. They used enzyme in the ratio of about 1 to 2 to 1. Fit each of them (Section 6 tells how, and why the last flask of two of them is left out).

| Experiment | Enzyme | $V_\mathrm{max}$ in degrees per minute | $K_\mathrm{M}$ in mmol/L |
| --- | --- | --- | --- |
| 1 | 1 | 0.039 | 18 |
| 2 | 2 | 0.080 | 18 |
| 4 | 1 | 0.040 | 21 |

The top speed goes with the enzyme. The Michaelis constant stays, within an error of about 3 for the last one, which has only five points (@fig:m1-11-same-half-point).

::: figure fig:m1-11-same-half-point {fig=m1-11-same-half-point width=1 alt="Rate in degrees per minute against sucrose from 0 to 400 millimoles per litre. Filled circles for the full amount of enzyme follow a curve that levels off near 0.08. Open squares and open triangles for half the amount follow two curves near 0.04. A dotted line at 18 millimoles per litre meets each curve at half of its height."}
Three experiments: circles with the full amount of enzyme, squares and triangles with half. The height of the curve doubles with the enzyme, and the half point stays where it is, near \qty{18}{mmol/L}. The points are from Michaelis and Menten [@michaelis1913], and the curves are our fits.
:::

::: check chk:m1-11-read-km
A curve of rate against substrate levels off at 60 units. It passes 15 units at \qty{2}{mmol/L}. How large is $K_\mathrm{M}$?
:::
