---
title: Each arrow is an assumption
---

A sailor who had the cold in the first week begins to sneeze again in the fourth. Is this another cold, or the same one a second time? For your model it matters a great deal, because your drawing has no arrow from $R$ back to $S$. Nobody said a word about that arrow. Yet the drawing says loudly: *whoever has recovered is safe*. A missing arrow is a claim, exactly as an arrow is.

::: definition def:f5-01-model-assumption (Model assumption) {lean="none: this is a definition in words of a part of a model; there is no statement to prove"}
A **model assumption** is a statement about the world that a model takes as true without testing it. It can stand in an arrow, in a missing arrow, in a rule or in what is left out.
:::

An assumption is not a fault. Without assumptions there is no model. The fault is to have one and not to know it. An explanation in words hides its assumptions well. Boxes and arrows bring them out into the light, where a friend can point at one and say "that is wrong". This is one of the main reasons to write a model down at all [@servedio2014].

## Go hunting for them

Take the drawing and ask four questions. What does each box treat as the same? What does each arrow say? Which arrow is missing? Who pushes on it? Here is what the ship gives.

| Where to look | What it claims | When it is wrong |
| --- | --- | --- |
| The box $I$ | All ill people are alike | Some cough more than others |
| The arrow *catch* | Everybody meets everybody equally often | Two crews work in two halves of the ship |
| The arrow *recover* | Each day the same share gets well | Nobody gets well on the first day |
| No arrow from $R$ to $S$ | Recovered people stay safe | Protection fades after some weeks |
| No arrow into $S$ | Nobody comes on board | The ship calls at a port |
| No box for the weather | Cold days are like warm days | People crowd together below deck when it rains |

Each line of the last column can be true for some ship. So the model is wrong. Now the good question, in the words of Box: which of these are mice, and which are tigers?

## Change one and look

A model lets you do what you cannot do with a real ship. Change one assumption, keep everything else, and run it again.

*A tiger.* Draw the missing arrow. Let each recovered person lose the protection at the rate $\omega$ (omega) of \qty{0.1}{d^{-1}}, so that the protection lasts ten days on average. In @fig:f5-01-one-more-arrow the outbreak no longer ends. The number of ill people falls from its peak, turns, swings a little, and settles at 10.

::: figure fig:f5-01-one-more-arrow {fig=f5-01-one-more-arrow width=1 alt="Panel a: boxes S, I and R in a row with solid arrows from S to I and from I to R, and a thick curved arrow from R back to S, named protection lost. Panel b: the number of ill people from day 0 to day 60. The solid line without the extra arrow peaks at 20 on day 7 and falls to 0. The dashed line with it peaks at nearly the same height, falls to 8 near day 22, rises to 11 near day 40 and stays near 10."}
One more arrow. (a) Protection is lost, so people go from $R$ back to $S$. (b) The number of ill people, calculated without the arrow (solid) and with it (dashed). All numbers are made up.
:::

::: example ex:f5-01-where-it-settles (Why 10, and not some other number?)
When the numbers have come to rest, each box gains as much as it loses. Look at the box $I$ first. It gains $\beta S I/N$ and loses $\gamma I$. With $I$ above 0, the two are equal when $\beta S/N = \gamma$, so
$$ S = \frac{\gamma N}{\beta} = \frac{0.4 \times 100}{0.8} = 50. $$
The other 50 people are in $I$ and $R$. The box $R$ gains $0.4 \times I$ and loses $0.1 \times R$, so $R$ is four times $I$. Four parts and one part make 50, and one part is $I = 10$, with $R = 40$.

*Check with the flows.* New cases: $0.8 \times 50 \times 10/100 = 4$ per day. Recovered: $0.4 \times 10 = 4$. Protection lost: $0.1 \times 40 = 4$. Four people walk round the circle each day, and no box changes.
:::

One arrow turned an outbreak that ends into a disease that stays. When a model fails badly, look at the arrows first and at the numbers second.

*A mouse, or perhaps not.* Now split the ship into two halves of 50 people that meet seldom: of every 20 meetings that a person has, 19 are in the same half. The first five ill people are all in one half. Run it, with six boxes in place of three. In the end 16 people have never been ill, as before. For the question "how many are spared?" the halves hardly matter. But fewer people are ill at the same time, 15 at the peak and not 20, because one half falls ill later than the other. For the question "how many beds do we need?" the same assumption is no mouse.

So an assumption is good or bad for a question, and not by itself. This is the lesson of the map again.

::: check chk:f5-01-find-the-assumption
"Each hen lays five eggs a week, so 20 hens lay 5,200 eggs in a year." Write down three assumptions in this model. Which of them would you check first?
:::

::: check chk:f5-01-which-one-broke
An outbreak on a real ship had two peaks, three weeks apart, and nobody was ill twice. Which assumptions of the ship model could be broken, and which one is not?
:::

You have a model and you know what it takes for granted. What may you now ask it to do?
