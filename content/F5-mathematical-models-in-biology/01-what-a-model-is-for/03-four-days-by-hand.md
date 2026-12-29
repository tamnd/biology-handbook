---
title: Four days by hand
---

Five people on the ship are ill this morning. How many will be ill tomorrow? The drawing says that there are two flows, so ask twice: how many recover today, and how many catch it?

*Recover.* Say that people with this cold are ill for two and a half days on average. Then on each day a share of $1/2.5 = 0.4$ of the ill get well. Of 5 ill people that is $0.4 \times 5 = 2$.

*Catch.* Say that each ill person, on a ship where everybody else is healthy, would pass the cold to 0.8 others in a day: four people in five days. But the cough also meets people who are ill already or who are over it, and there it does nothing. Of 100 people 95 can still catch it, so each ill person infects $0.8 \times 95/100 = 0.76$ others. Five ill people infect $5 \times 0.76 = 3.8$.

So tomorrow $S = 95 - 3.8 = 91.2$, and $I = 5 + 3.8 - 2 = 6.8$, and $R = 0 + 2 = 2$.

Did you stop at 3.8 people? Good. The number is what you would find on average, if the same story ran on a thousand such ships. On one ship it may be 3 or 4 or 6. Chapter 12, Small numbers, is about the difference.

## Fill the table

Do the same with day 1, and the row for day 2 comes out. Cover the last three rows of @tbl:f5-01-four-days with a sheet of paper and work them out yourself.

| Day | New cases that day | Recovered that day | $S$ | $I$ | $R$ |
| --- | --- | --- | --- | --- | --- |
| 0 | | | 95 | 5 | 0 |
| 1 | $0.8 \times 95 \times 5/100 = 3.8$ | $0.4 \times 5 = 2.0$ | 91.2 | 6.8 | 2.0 |
| 2 | $0.8 \times 91.2 \times 6.8/100 = 5.0$ | $0.4 \times 6.8 = 2.7$ | 86.2 | 9.0 | 4.7 |
| 3 | $0.8 \times 86.2 \times 9.0/100 = 6.2$ | $0.4 \times 9.0 = 3.6$ | 80.0 | 11.7 | 8.3 |
| 4 | $0.8 \times 80.0 \times 11.7/100 = 7.5$ | $0.4 \times 11.7 = 4.7$ | 72.5 | 14.5 | 13.0 |

: Four days on the ship. The numbers are made up. They are rounded for the page only, so your last digit may differ by one. {#tbl:f5-01-four-days}

You have done the same thing four times, and what you do again and again can be written as a rule. The Greek letter $\beta$ (beta) stands for the 0.8, and $\gamma$ (gamma) for the 0.4. Let $N = S + I + R$ be all the people on board, and let $\Delta t$ (delta $t$) be the length of one step, here one day.

::: model mod:f5-01-ship (The cold on the ship) {lean="none: a model is a set of assumptions about the world; the statements that follow from it are derived below"}
*Assumptions.* Nobody comes on board or leaves. Everybody meets everybody else with the same chance. Whoever has the cold can pass it on, with the same strength on each day. Whoever has recovered does not catch it again.

*The rule for one step.* Each box changes by what comes in minus what goes out:
$$ \Delta S = -\beta \, \frac{S I}{N} \, \Delta t, \qquad \Delta I = \beta \, \frac{S I}{N} \, \Delta t - \gamma I \, \Delta t, \qquad \Delta R = \gamma I \, \Delta t. $$ {#eq:f5-01-ship-step}
Here $\Delta S$ is the change of $S$ in one step: the new value minus the old one.

*Where it fails.* With few ill people chance decides and not the average. On a real ship people in one cabin meet far more often than others.
:::

The term $\gamma I$ is the arrow *recover*, and $\beta S I/N$ is the arrow *catch*. Read this one aloud with its parts. $\beta I$ is how many people the ill would infect in a day if all others were healthy. $S/N$ is the share of the meetings that meet somebody who can still catch it.

## Two numbers that do not move

In the table $S$, $I$ and $R$ change on each day. The numbers $\beta$ and $\gamma$ do not: they say what kind of cold it is and what kind of ship.

::: definition def:f5-01-model-parameter (Model parameter) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
A **model parameter** is a quantity in the rules of a model that stays the same while the model runs. You choose it before the start, from a measurement or by an assumption.
:::

Does the number change while you go from row to row? Then it is a state variable. Do you set it once and leave it? Then it is a parameter. Which of the two it is, is your choice: the trees in a wood are a parameter in a model of one week and a state variable in a model of a century.

::: example ex:f5-01-units (The unit of β)
In the rule, $\beta S I \Delta t / N$ must count people. $S$, $I$ and $N$ count people, so $SI/N$ does too. Then $\beta \, \Delta t$ must have no unit, and $\beta$ is a number *per day*. For the ship, on day 0:
$$ \beta \, \frac{S I}{N} \, \Delta t = \qty{0.8}{d^{-1}} \times \frac{95 \times 5}{100} \times \qty{1}{d} = 3.8. $$
In the same way $\gamma$ is \qty{0.4}{d^{-1}}, and $1/\gamma$ is \qty{2.5}{d}, the mean time for which a person is ill.
:::

## Let it run to the end

A computer, or a patient person with a calculator, does the other days. @fig:f5-01-ship-run shows 30 of them.

::: figure fig:f5-01-ship-run {fig=f5-01-ship-run width=1 alt="Number of people from 0 to 100 against the day from 0 to 30. The solid line S, not yet ill, falls from 95 to 16, most steeply between day 4 and day 10. The dashed line I, ill, rises from 5 to a peak of 20 on day 7 and falls to nearly 0. The dotted line R, recovered, rises from 0 to 84. Marks at day 0 to day 4 show the table made by hand. A note reads 16 never ill."}
The whole outbreak, calculated with steps of one day. The marks on the lines are the days that you worked out by hand. The numbers are made up.
:::

Now the ship tells you something that you did not put in. The number of ill people has its peak of 20 on day 7 and falls. On day 30 hardly anybody is ill, and 16 people have never been. No rule said "stop at 16".

Is it a result or a mistake in the sums? Always test a rule where you know the answer:

- *Nobody is ill.* With $I = 0$ both flows are 0, and nothing ever happens. A cold does not come from nowhere. Right.
- *Nearly everybody can still catch it.* Then $S/N$ is close to 1, and $I$ grows in one day by the factor $1 + \beta \Delta t - \gamma \Delta t = 1 + 0.8 - 0.4 = 1.4$. This is the growth by a fixed factor that Volume F1 met with bacteria. From 5 to 6.8 it is 1.36, because $S/N$ is 0.95 and not 1.

::: check chk:f5-01-shorter-illness
Someone finds that people with this cold are ill for less than two days, so that $\gamma$ is \qty{0.6}{d^{-1}} and all else is the same. Work out day 1. Does the number of ill people still grow? What do you expect for the number who never catch it?
:::

## From steps to rates

A cold does not wait for midnight to pass on. Take steps of an hour, then of a minute. Divide each line of @eq:f5-01-ship-step by $\Delta t$. On the left stands the change of $S$ per day, and with ever smaller steps this becomes the rate of change that calculus writes as $\mathrm{d}S/\mathrm{d}t$. On the right nothing new appears:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\beta \, \frac{S I}{N}, \qquad \frac{\mathrm{d}I}{\mathrm{d}t} = \beta \, \frac{S I}{N} - \gamma I, \qquad \frac{\mathrm{d}R}{\mathrm{d}t} = \gamma I. $$ {#eq:f5-01-ship-rates}

Here is the last picture of the opening plate. Each term stands for one arrow, and a flow that leaves one box with a minus sign enters another with a plus sign. If you can go from the drawing to the equations and back, you can read most models in this volume.

You need not solve these equations now. Chapter 2, Discrete steps, stays with rules that go step by step, and Chapter 3, Rates of change, lets the steps get small.

The rule gave a rise, a peak and 16 people who were spared. How much of this is the cold, and how much is what you assumed?
