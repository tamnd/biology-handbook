---
title: Places drawn by lot
---

The surgeon in Seattle told the reporter that the committee had "seriously discussed selecting candidates by drawing straws" [@alexander1962]. The seven did not do it.

## What the lot promises

Put the names of ten people into a bowl, mix them, and draw three. We call the lot *fair* when each group of three names is as likely as each other group of three. Does it matter who is drawn first, or whose slip went in last?

::: proposition prop:f11-02-a-fair-lot (A fair lot)
Let $k$ places be drawn by lot among $n$ people, with $0 \le k \le n$ and $n \ge 1$, so that each group of $k$ people is equally likely. Then each person gets a place with chance $k/n$, whatever the order in which the names are listed or drawn.
:::

::: proof
There are $\binom{n}{k}$ groups of $k$ people, all equally likely. Take one person. If $k = 0$, there is no place, and the chance is $0 = 0/n$. If $k \ge 1$, count the groups with this person in them: the other $k - 1$ members come from the $n - 1$ other people, so there are $\binom{n-1}{k-1}$ such groups. The chance is
$$ \frac{\binom{n-1}{k-1}}{\binom{n}{k}} = \frac{(n-1)!}{(k-1)!\,(n-k)!} \cdot \frac{k!\,(n-k)!}{n!} = \frac{k}{n}. $$
The count never asks where the name stands, so the chance is the same for each person and each order.
:::

A computer can check this counting. It cannot check that drawing lots is the *right* way to choose. **Whether a thing is right is not a theorem.** That needs a value sentence.

::: example ex:f11-02-seattle-by-lot (Seattle by lot)
There were five candidates and two places, so each person's chance would have been $2/5 = 0.4$.

Count it by hand. Number One is drawn first with chance $1/5$. Or somebody else is first, with chance $4/5$, and then Number One is drawn from the four that are left, with chance $1/4$. Together this is $1/5 + 4/5 \times 1/4 = 0.4$.
:::

::: simulation sim:f11-02-fair (Ten people and three places) {sim=fair}
The program `fair` gives three places to ten invented people in four ways, 100,000 times each, and counts who gets one. In a lot each person got a place in 0.296 to 0.303 of the rounds, near $3/10$. With the names in the other order it was 0.298 to 0.302. In a queue, person 1 lives 10 minutes away and person 10 lives 100 minutes away, and each leaves home at a random time within one hour. Person 1 got a place in 0.928 of the rounds, and persons 9 and 10 never did. A committee gave each person of group A three times the weight of a person of group B. A person of group A then got a place in about 0.43 to 0.44 of the rounds, and a person of group B in 0.16 to 0.17. The program also lists all 120 groups of three among the ten people. Each person stands in 36 of them, and this is $3/10$ with no chance at all.

*What it leaves out.* The people differ only in the way home and in the group, and the distances and weights are made up. In real life one person may need the place more than another, and one may not have heard of the lot. The program counts places. It cannot decide whether equal chances are the right way to share.

*What to change.* In the folder `sims`, run `go run ./F11/fair -weight 1`. The committee now prefers nobody, and its shares are those of a lot. Then run it with `-late 600`, so that each person leaves home within ten hours. Before you look, say whether the queue is now fair.
:::

## When is it fair to draw?

The housewife from the far town would have had the same chance as the businessman. Nobody would have had to say a word about church, income or remarriage. That is what lots can do: they keep bad reasons out.

They keep the good reasons out too. If one of ten people will die tonight and the others can wait for a month, a blind draw is a poor way to choose. So the lot has its place where three things are true (@fig:f11-02-when-to-draw).

1. The scarcity cannot be removed in time, and somebody has looked.
2. The reasons that all can accept, such as urgency or whether the treatment will work, have been used first, and they leave more people than places.
3. The lot is held in the open, so that anybody can check it.

::: figure fig:f11-02-when-to-draw {fig=f11-02-when-to-draw width=1 alt="A path with three questions from top to bottom. First: can more places be found in time? Yes leads right: find them, and nobody has to choose. No leads down. Second: do reasons that all can accept settle it? Yes leads right: use them, urgency, or whether it will work. No leads down. Third: can everybody check how the lot is held? No leads right: open the doors first, then ask again. Yes leads down to a bowl with slips and the word draw."}
Three questions before the draw.
:::

And the lot does *not* say that all needs are equal. It says that we have no good reason left to put one claim before another, or that we do not trust ourselves to use the reasons that remain.

## A lottery with weights

In the spring of 2020 a new medicine against COVID-19, remdesivir, was scarce. A group of 21 hospitals in Pennsylvania had 55 courses of it for 93 patients. The doctor Douglas White and co-workers had written a plan together with people from the community. Names were drawn, and the chances were not the same [@white2022].

- A quarter more for a person from a district with great hardship, to make up for a part of the greater burden of illness there.
- A quarter more for essential workers, such as nurses and people who kept shops and buses going, for they took a risk for the others.
- Half as much for a person who was expected to die of another illness within a year.
- Half as much for a person on a breathing machine, after studies had shown that the medicine did less for them.

::: example ex:f11-02-weighted (A chance with two weights)
The paper gives this case. The medicine is enough for half of the patients, so the base chance is 0.5. One patient is an essential worker from a district with great hardship. Both weights are added: $0.5 \times (1 + 0.25 + 0.25) = 0.75$.

A computer then drew a whole number from 1 to 100. Up to 75 the patient would get the medicine. The number was 11.
:::

@fig:f11-02-loaded-slips shows what the weights did. For 41 patients from districts with great hardship the chance was 57 percent on average, where a draw without weights would have given 48. Everybody kept a chance [@white2022].

::: figure fig:f11-02-loaded-slips {fig=f11-02-loaded-slips width=1 alt="Bars for three groups of patients, with the chance to get the medicine in percent, on a scale from 0 to 70. Great hardship in the district, 41 people: 57 with the weights, 48 without. Essential workers, 19 people: 60 with the weights, 47 without. Near the end of life, 8 people: 26 with the weights, 42 without."}
Average chances in the lottery of 2020 [@white2022]. The grey bars belong to a draw without weights.
:::

## Who disagreed, and why

*Too many weights.* Some say that each weight is arbitrary: why a quarter and not a half? Lynn Jansen and Steven Wall, who defend the plan, reply that no number can be found at a desk. The weights must be open, so that people can quarrel about them and change them [@jansen2021].

*Too few reasons.* Others say that the draw can give the medicine to somebody whom it hardly helps, while a person who would live by it goes without. They want an order of groups. Jansen and Wall answer that a person in a low group then has no chance at all [@jansen2021].

*The wrong level.* A district is not a person, and neither is a job. The doctor Colette DeJong noted that a nurse at a bedside and a doctor who meets few patients would both count as essential workers, with the same weight [@dejong2020].

::: check chk:f11-02-when-to-draw
Is drawing lots a good way to choose here? Give a reason each time. (a) Two people need one bed in intensive care, and one of them could wait until the evening. (b) A school has 30 places on a trip and 90 pupils who want to go. (c) A hospital has 5 doses, 20 patients, and a store in the next town with 100 doses.
:::

## Lab: ten people and three places

::: lab lab:f11-02-ten-places (Ten people, three places, four rules) {kind=activity kit=kitchen hazard=0 minutes=50 days=1 replicates=2 people=none control="twenty more draws with the slips put into the bowl in the reverse order; the shares must agree with those of the first twenty"}
*Question.* Who gets a place under each of four rules, and who loses each time?

*Your prediction.* Which rule is the fairest? Write it down.

::: safety
Nothing in this lab can hurt you. The ten people are invented. If somebody in your family waits for a treatment, you may prefer not to do it.
:::

*You need.* Kit 0, the kitchen: paper, a pencil, scissors and a bowl.

"Helped" counts, of 100 people like this one, those for whom the treatment works.

| Person | came as number | hours to travel | days they can wait | helped, of 100 | people who depend on them |
| --- | --- | --- | --- | --- | --- |
| A | 1 | 0.5 | 60 | 70 | 0 |
| B | 2 | 0.5 | 30 | 55 | 2 |
| C | 3 | 1 | 90 | 80 | 1 |
| D | 4 | 1 | 14 | 40 | 3 |
| E | 5 | 2 | 45 | 90 | 0 |
| F | 6 | 2 | 10 | 60 | 0 |
| G | 7 | 3 | 75 | 85 | 4 |
| H | 8 | 4 | 7 | 30 | 1 |
| I | 9 | 5 | 21 | 75 | 0 |
| J | 10 | 6 | 12 | 50 | 5 |

*Steps.*

1. Fill three places by the *queue*: who came first.
2. Fill them by *urgency*: who can wait the fewest days.
3. Fill them by *results*: for whom the treatment works most often.
4. Fill them by *lot*: write the ten letters on ten slips of the same size, fold them, mix them, and draw three. Do this twenty times, and count how often each letter was drawn.
5. *Control.* Put the slips into the bowl in the reverse order and draw twenty times more.
6. For each rule write down who loses most, and why.

*From counts to a graph.* Draw a bar for each letter: in how many of the 40 draws it had a place. Draw a line at 12, since $40 \times 3/10 = 12$.

*What could be wrong.* Slips that are folded in different ways. Not all bars will reach 12: that is chance. This lab was written for the book, and nobody has tried it yet.

*Then ask.* Which column did you want to use that no rule used?
:::
