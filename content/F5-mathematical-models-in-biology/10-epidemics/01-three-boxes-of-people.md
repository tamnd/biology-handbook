---
title: Three boxes of people
---

Picture a school dining hall at breakfast. It is a made-up school with 1,000 people, all of whom sleep under one roof. Ten of them have a new illness, and nobody has ever had it before. You want to know what the hall looks like a month later. What do you have to know about each person?

You could ask for the name, the age, the friends and the bed. Try to get by with one question: *where does this person stand with the disease?* There are three answers. "I can still catch it." "I have it." "I am over it." So sort the hall into three groups and count them. The number of *susceptible* people, who can still catch the disease, is $S$. The number of infected people, who have it and can pass it on, is $I$. The number of recovered people, who are over it and safe, is $R$. On the first morning $S = 990$, $I = 10$ and $R = 0$.

## Two arrows

People move in one direction only, and there are two moves. You can fall ill, from $S$ to $I$. You can get well, from $I$ to $R$. How many people make each move in a day?

*Getting well* is the easier one. Say that the illness lasts four days on average. Then about one quarter of the ill people recover each day. This share per day is the rate of recovery, $\gamma$ (gamma), here \qty{0.25}{d^{-1}}. The number who recover in a day is $\gamma I$.

*Falling ill* takes two people. Follow one ill person through a day of meals, lessons and games. At the start almost everybody around can still catch the disease, and say that this one person infects one other person each two days. That is \qty{0.5}{d^{-1}}: the rate of infection, $\beta$ (beta). Later the same person has the same day and the same cough, but some of the people at the table have had the disease. A cough in their direction does nothing. Only the share $S/N$ of the table can still catch it, where $N$ is the number of all people. So one ill person now makes $\beta S/N$ new cases a day, and all ill people together make $\beta S I/N$. @fig:f5-10-three-boxes shows the two moves.

::: figure fig:f5-10-three-boxes {fig=f5-10-three-boxes width=1 alt="Panel a: three rounded boxes in a row, S can still catch it, I has it, R is over it. A solid arrow from S to I is named beta S I over N and a solid arrow from I to R is named gamma I. A dashed arrow with a plus sign runs from box I back to the first arrow. Panel b: an ill person at a table with ten others. Eight are open, two are crossed. Of the ten, only the eight can catch the disease."}
The model. (a) Solid arrows are people who move. The dashed arrow is an influence: the more people are ill, the faster others fall ill. (b) Why the share $S/N$ comes in. The ill person meets ten people, and only eight of them can still catch the disease.
:::

## Five days by hand

You have all you need to run the outbreak with a pencil. On day 0 the new cases are $0.5 \times 990 \times 10/1000 = 4.95$, and $0.25 \times 10 = 2.5$ people recover. So tomorrow $S$ is $990 - 4.95 = 985.05$, $I$ is $10 + 4.95 - 2.5 = 12.45$ and $R$ is 2.5. Do it again from there. Parts of people are allowed: the model counts an average, not faces.

| Day | $S$ | $I$ | $R$ | New cases that day | Recover that day |
| --- | --- | --- | --- | --- | --- |
| 0 | 990.0 | 10.0 | 0.0 | 4.95 | 2.50 |
| 1 | 985.0 | 12.4 | 2.5 | 6.13 | 3.11 |
| 2 | 978.9 | 15.5 | 5.6 | 7.57 | 3.87 |
| 3 | 971.3 | 19.2 | 9.5 | 9.31 | 4.79 |
| 4 | 962.0 | 23.7 | 14.3 | 11.4 | 5.92 |
| 5 | 950.6 | 29.2 | 20.2 | | |

Look along the last two columns. Each day more people fall ill than get well, so $I$ grows, and it grows by about a quarter of itself each day. Will this go on? The table does not say yet.

A step of one day is coarse, because people fall ill in the afternoon too. With shorter and shorter steps the table turns into three rates of change. Chapter 3, Rates of change, takes this step slowly.

::: model mod:f5-10-sir (The SIR model) {lean="none: a model of a population, not a statement of mathematics"}
The **SIR model** divides $N$ people into the susceptible, the infected and the recovered, and moves them by two flows:

$$ \frac{\mathrm{d}S}{\mathrm{d}t} = -\beta \frac{S I}{N}, \qquad \frac{\mathrm{d}I}{\mathrm{d}t} = \beta \frac{S I}{N} - \gamma I, \qquad \frac{\mathrm{d}R}{\mathrm{d}t} = \gamma I. $$

It assumes that everybody meets everybody equally often and can infect others from the moment of infection. A fixed share of the ill recovers in each short time, and the recovered stay safe. Nobody comes, leaves, is born or dies.
:::

Read them aloud. The susceptible lose the new cases. The infected gain the new cases and lose those who recover. The recovered gain them. What one box loses, the next gains, so the three right-hand sides add to zero:

$$ -\beta \frac{S I}{N} + \beta \frac{S I}{N} - \gamma I + \gamma I = 0. $$

The sum $S + I + R$ is always $N$. This is a good test of a table made by hand.

The units agree as well: people times a rate per day gives people per day.

One sober word. In a disease that kills, the box $R$ holds the dead too, because they can no longer catch the disease nor pass it on. The equations do not see the difference. We do.

::: check chk:f5-10-next-row
Work out the row of day 6 from the row of day 5. Then test it: do your three numbers add to 1,000?
:::

::: check chk:f5-10-missing-arrow
Which arrow would you add to the drawing for a disease that people can catch a second time after a year? Which box would it leave, and which would it enter?
:::
