---
title: Summary
---

@fig:f5-01-summary puts the chapter on one page.

::: figure fig:f5-01-summary {fig=f5-01-summary width=1 alt="A loop of six stations: question, story, boxes and arrows, rule, run, compare with the world. From compare an arrow named mend leads back to boxes and arrows. In the middle stand the words describe, predict, explain."}
How a model is made. Most of the way is a circle, and you go round it more than once.
:::

A map on the wall helps a traveller who asks where to change, and it fools one who asks for the shorter way (@ev:f5-01-paddington). A mathematical model is such a map, made of quantities and rules for one question (@def:f5-01-mathematical-model). All models are wrong, so ask what is *importantly* wrong (@sec:a-wrong-map-that-works).

A story becomes a drawing in five steps (@mech:f5-01-story-to-boxes). Along a solid arrow something moves from box to box. A dashed arrow with a sign says that one quantity pushes on a flow. The numbers in the boxes are the state variables: all that you must know to go on (@def:f5-01-state-variable).

On the ship, new cases per day are $\beta S I/N$ and recoveries are $\gamma I$ (@mod:f5-01-ship). The parameters $\beta$ and $\gamma$ stay the same while the model runs (@def:f5-01-model-parameter). With small steps the rule becomes three rates of change, one for each box (@eq:f5-01-ship-rates).

Each arrow is an assumption, and so is each arrow that is missing (@def:f5-01-model-assumption). Let protection fade, and the outbreak settles at 10 ill people in place of ending (@ex:f5-01-where-it-settles). Whether an assumption matters depends on the question (@sec:each-arrow-is-an-assumption).

Dolbear's rule describes how fast crickets chirp, and it predicts a temperature. In another garden the form held and the numbers did not (@ev:f5-01-crickets). The rule explains nothing, and it talks nonsense outside the range of its data (@sec:crickets-that-tell-the-temperature).

The number of ill people rises only while $S > \gamma N/\beta$, which is 50 on the ship (@prop:f5-01-turning-point). So an outbreak can stop while many have never been ill. The model shows that this reason is *enough*. Whether it *was* the reason needs a measurement at which two explanations differ (@sec:why-the-cold-stops).

A sketch, a table and a rule of one story answer different questions (@lab:f5-01-one-story-three-models), and you now have all three of your own (@sec:your-own-model). The same drawing serves for a channel and for a wood, as far as the assumptions hold (@sec:boxes-across-scales). Most wrong ideas take one use of a model for another (@sec:wrong-ideas-about-models).

## New terms

| Term | Section |
| --- | --- |
| mathematical model | @sec:a-wrong-map-that-works |
| state variable | @sec:boxes-and-arrows-for-a-ship |
| model parameter | @sec:four-days-by-hand |
| model assumption | @sec:each-arrow-is-an-assumption |

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $S$, $I$, $R$ | number of people who can still catch the disease, who have it now, who are over it | 1 | @sec:boxes-and-arrows-for-a-ship |
| $N$ | number of people in all boxes of the model | 1 | @sec:four-days-by-hand |
| $t$, $\Delta t$ | time, length of one step | day | @sec:four-days-by-hand |
| $\beta$ | rate of infection | 1/day | @sec:four-days-by-hand |
| $\gamma$ | rate of recovery | 1/day | @sec:four-days-by-hand |
| $\omega$ | rate at which protection is lost | 1/day | @sec:each-arrow-is-an-assumption |
| $C$ | number of chirps in one minute | 1 | @sec:crickets-that-tell-the-temperature |
| $T$ | temperature of the air | °C | @sec:crickets-that-tell-the-temperature |

## Recall

Close the book and answer on paper. The last three questions go back to earlier volumes.

::: check chk:f5-01-recall
1. What does the map on the wall keep, and what does it lose?
2. What are the three parts of a mathematical model?
3. Draw the ship with its boxes, its two solid arrows and its dashed arrow.
4. How do you tell a state variable from a parameter?
5. What does the factor $S/N$ do in the rule for new cases?
6. Why does the number of ill people begin to fall while many people can still catch the cold?
7. What is the difference between a model that predicts and one that explains? Give an example of each.
8. Volume F1, Growth: a bacterium doubles every 20 minutes. Why does a flask of bacteria not follow this rule for two days?
9. Volume F1, The envelope: you give an estimate as a low and a high value. How do you find one middle value from the two?
10. Volume F1, Honest digits: a calculator shows 86.24256 people. How many digits do you write for the ship, and why?
:::
