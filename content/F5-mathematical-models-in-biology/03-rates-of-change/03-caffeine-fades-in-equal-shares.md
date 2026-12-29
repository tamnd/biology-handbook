---
title: Caffeine fades in equal shares
---

The cup on the farm is empty. In the next hour the caffeine passes from the gut into the blood. In the liver enzymes change it, molecule by molecule, into other substances. How long will it stay? (We ask how a substance leaves the blood. This section gives no advice on what to drink, and no dose of a medicine.)

In 1984 Ester Zylber-Katz, Liora Granit and Micha Levy followed caffeine in the blood of twelve healthy people. On average, half of what was there was gone after 5.7 hours [@zylberkatz1984]. You know such a time from Volume F2, the half-life of a reactant. There it belonged to reactions of the first order. Here is the same law in a living body. Where does it come from, and what else does it say?

## Each molecule has the same chance

Think of one molecule of caffeine. In each pass through the liver it may meet a free enzyme or not. As long as most of the enzyme is free, its chance to be changed in the next minute is the same as for each other molecule, now and later. So with twice as many molecules, twice as many are changed in each minute.

That is a term of the kind "for each one". Let $c$ be the concentration of caffeine in the blood in milligrams per litre, and $g$ the rate of loss. With a half-life of 5.7 hours, $g$ is about 0.12 per hour, as you will see below. Start at 4 milligrams per litre, a made-up number, and take steps of one hour. In the first hour the loss is $0.12 \times 4.00 = 0.48$. Fill in the next steps yourself.

| Hour | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| Lost in the step before | | 0.48 | 0.42 | 0.37 | 0.33 | 0.29 | 0.25 |
| Left, with steps of one hour | 4.00 | 3.52 | 3.10 | 2.73 | 2.40 | 2.11 | 1.86 |
| Left, by the equation itself | 4.00 | 3.55 | 3.15 | 2.79 | 2.48 | 2.20 | 1.95 |

The amount lost becomes smaller from hour to hour, and the share lost stays the same: 12 percent of what is there. This is the mark of the law.

::: definition def:f5-03-exponential-decay (Exponential decay) {lean="none: a name for the solutions of one equation; the derivation below finds them"}
**Exponential decay** is a fall in which everything that is present has the same rate of loss $g$, whatever amount is present and however long it has been there. Its rate equation is
$$ \frac{dc}{dt} = -g\,c. $$ {#eq:f5-03-decay}
:::

## The curve that obeys the law

We want the concentration at each time, and not only the speed of its fall.

::: derivation der:f5-03-decay-solution (The amount that is left after a time) {lean="none: the uniqueness of solutions of linear equations is in Mathlib; the steps are written out here"}
*Step 1. Bring all that depends on $c$ to one side.* As long as $c$ is above zero we may divide @eq:f5-03-decay by it. The change per time as a share of what is there, $(1/c)\,dc/dt$, is always $-g$.

*Step 2. See a derivative on the left.* Compare $c$ with its start $c_0$. The ratio $c/c_0$ is a pure number, and by the chain rule the derivative of its logarithm with respect to time is $1/c$ times the rate of change of $c$. So
$$ \frac{d}{dt} \ln\frac{c}{c_0} = -g. $$

*Step 3. Add up from the start to the time $t$.* The logarithm starts at $\ln 1 = 0$ and falls at the constant speed $g$, so
$$ \ln\frac{c}{c_0} = -g\,t. $$

*Step 4. Undo the logarithm.*
$$ c(t) = c_0\,e^{-g t}. $$ {#eq:f5-03-decay-solution}
:::

Check the result. At $t = 0$ the exponential is 1, and $c = c_0$. And the derivative of $c_0 e^{-gt}$ is $-g c$, as the law demands.

The half-life follows. When $c$ is half of $c_0$, then $e^{-g t} = 1/2$, so $g t = \ln 2$, and

$$ t_{1/2} = \frac{\ln 2}{g}. $$ {#eq:f5-03-half-life}

The start $c_0$ has gone. From 4 to 2 takes as long as from 2 to 1 and from 0.2 to 0.1.

::: example ex:f5-03-coffee-at-seven (Coffee at seven, bed at eleven)
*The rate.* The half-life is $t_{1/2} = \qty{5.7}{h}$. Turn @eq:f5-03-half-life round: $g = \ln 2/t_{1/2} = \qty{0.122}{1/h}$.

*What is left after four hours.* Say that at seven the blood holds $c_0 = \qty{4.0}{mg/L}$. At eleven the time is $t = \qty{4.0}{h}$, and
$$ c = c_0\,e^{-g t} = \qty{2.46}{mg/L}. $$
So about 61 percent is still there. At seven in the morning, after twelve hours, it is still 23 percent.

*A check with halves.* Twelve hours are 2.1 half-lives, and after two a quarter is left.
:::

There is a second number for the pace. After the time $1/g$ the exponential is $e^{-1}$, so 37 percent is left. A problem at the end shows that $1/g$ is also the mean time that a molecule stays in the blood. For caffeine it is 8.2 hours. The mean stay is longer than the half-life, because a few molecules stay for a long time.

## People are not all the same

The rate $g$ is a parameter, and it differs from person to person. William Parsons and Allen Neims found a mean half-life of 3.5 hours in 13 people who smoked and 6.0 hours in 13 who did not [@parsons1978]. Women who took a contraceptive pill with oestrogen had a mean of 7.9 hours, against 5.4 hours in nine women who took none [@abernethy1985]. These are means of small groups. Nobody can read their own half-life from them.

The rate $g$ also hides two facts in one number: the volume of blood that the liver cleans in each hour, divided by the volume through which the caffeine is spread. The first is called [[drug-clearance>]], a subject of Volume H2.

What does the model leave out? It says nothing about the first hour, when the gut still delivers. It treats the body as one well-stirred box. And it assumes that most of the enzyme is free. The next section shows how to test this on a sheet of paper.

::: check chk:f5-03-two-half-lives
A substance has a half-life of 6 hours. How much of it is left after 12 hours, after 18 hours and after 3 hours? The last one is not 75 percent. Why?
:::
