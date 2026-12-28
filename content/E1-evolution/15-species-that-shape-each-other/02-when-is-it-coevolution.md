---
title: When is it coevolution?
---

Two traits that fit each other are easy to find. A long bill fits a long flower, and a resistant snake fits a poisonous newt. In 1980 Daniel Janzen wrote a note of two pages to say that such a fit is not enough [@janzen1980]. It may have come about in many ways. So what do you have to show?

## Three things to show

Take species A and species B with traits that fit. To say that the two have shaped each other, you need three things.

1. *Change in A.* The trait of A is inherited in part, and it has changed since the ancestor.
2. *Change in B.* The same holds for the trait of B.
3. *Each is a cause of the change in the other.* B selected on A, and A selected on B. Change in both for some third reason does not count.

The third point is the hard one, and it splits in two. You need the arrow from B to A *and* the arrow from A to B.

::: compare cmp:e1-15-rivals (Four ways to a good fit)
| | What happened | What you should find |
| --- | --- | --- |
| Shaping each other | each selected on the other | change in both after they met; each trait changes the offspring of the other species |
| One-sided change | only B changed, because of A | relatives of A without B have the same trait as A |
| Fit from before | both had the trait before they met | the trait is older than the meeting, on the tree |
| Third cause | heat, food or shared history changes both | the traits still go together where the two do not meet |
:::

::: principle prin:e1-15-two-arrows (A fit is not a cause) {scope="pairs or groups of species with traits that fit; the test needs the arrow in both directions" evidence=ev:e1-15-map}
That two species fit each other does not show that they shaped each other. You must show inherited change in both, and that each was a cause of selection on the other.
:::

## A map as a test

Where can you see the arrows? The pair of newt and snake lives in many places, from Canada to California. If each shapes the other, the two traits should go up and down together from place to place. Charles Hanifin and the Brodies tested this prediction [@hanifin2008].

::: evidence ev:e1-15-map (Newts and snakes at 28 places)
*Question.* Do the poison of the newts and the resistance of the snakes match, place by place?

*Method.* The team measured the poison in the skin of 383 newts from 28 places [@hanifin2008]. For the snakes of each place they found the amount of poison, by mouth, that makes an average female crawl at half her usual speed. Both numbers are in milligrams, so you can compare them directly.

*Control.* If the two traits had nothing to do with each other, places with much poison would have weak and strong snakes equally often.

*Result.* The means for newts ran from 0 to \qty{4.7}{mg}. The dose for snakes ran from \qty{0.10}{mg} to \qty{58}{mg}. In general, more poison went with more resistance: the rank correlation was 0.71. But 10 of the 28 places did not match. In all ten the snakes were ahead. Not once were the newts ahead.

*Rules out.* That the two traits are independent. Also ruled out is the simplest picture, a race that stays level everywhere.

*Open.* A match on a map does not say who drives whom. Something else that changes from place to place could move both.
:::

@fig:e1-15-newt-snake-map shows all 28 places. Look first for the places near the line, where an average newt slows an average snake to half its speed. Then look for the points far above it.

::: figure fig:e1-15-newt-snake-map {fig=e1-15-newt-snake-map width=0.9 alt="A plot of 28 places. The horizontal axis is the mean poison of a newt, from 0 at the left end to 10 milligrams, the vertical axis is the dose that halves the speed of a snake from 0.1 to 100 milligrams; above 0 each step on the axes is ten times the last. A dashed line marks where the two are equal. Most points lie near the line. Four filled points lie far above it at a middle amount of poison, near 0.5 milligrams, with doses from 16 to 58. Six filled points lie at the left, four of them at 0, with doses of 0.1 to 0.5. No point lies far below the line."}
Poison and resistance at 28 places. On the dashed line an average newt carries the dose that slows an average snake to half its speed. Filled points are the ten places that the authors call mismatched; at the four on the left edge no poison was found. Data from Table 1 of Hanifin and co-workers [@hanifin2008].
:::

The ten mismatches come in two kinds. At six places the newts have almost no poison. The snakes there are no better than their ancestors, and that is still more than enough. At the other four, all in California, the newts have a fair amount, and the snakes have run far ahead. San Mateo has an average newt with \qty{0.56}{mg}, and it takes \qty{58}{mg} to slow a snake there to half its speed. No newt can hurt such a snake, so selection for more resistance has stopped. The race has a winner at these places, at least for now.

Why is the winner always the snake? The authors point to the genes. A few changes in one channel can raise resistance by a factor of a hundred or more. More poison in a newt seems to come in smaller steps. This is a good guess and not a test.

## Does the snake shape the newt?

The harder arrow goes from snake to newt. In 2020 Hague and his co-workers went to nine places along one line through Washington and Oregon [@hague2020]. They measured poison and resistance, and they also read many neutral places in the genomes. From these you can see how closely the populations of one species are related.

For the snakes the answer was as expected. How resistant they were at a place was best predicted by how poisonous the newts were there. For the newts it was not. Their poison was best predicted by which newt populations are close relatives. Once this was taken into account, the resistance of the snakes told nothing more about the newts.

So the arrow from newt to snake is well supported. The arrow from snake to newt is weaker than the good story of the last section. Perhaps the snakes follow a map that the history of the newts has drawn. The authors do not say that snakes never select on newts. They say that this map does not need it. Whether snakes make newts more poisonous is an open question, even in the most famous case of an arms race.

Why do some places run hot and others stay cold? Newts wander and mate, and [[gene-flow>]] carries alleles from one place to the next. Chance shifts small populations. The volume on ecology calls the whole picture the [[geographic-mosaic-of-coevolution>]].

::: lab lab:e1-15-newt-snake-map (Who is ahead, and where?) {kind=data data=newt-snake-map minutes=60}
*Question.* At how many places are the snakes ahead of the newts, and at how many are the newts ahead of the snakes?

*Your prediction.* Write two numbers that add up to at most 28. Write also at which amount of poison you expect the most resistant snakes.

*Work.*

1. Open the table `newt-snake-map`. Each row is one place, with the mean poison of a newt and the dose that halves the speed of a snake, both in milligrams.
2. Add a column with the dose divided by the poison. A value of 1 means an even match. Four rows have no poison at all; write "no poison" there.
3. Sort the rows by this number. Look for a gap in the sorted list. Between which two places does it lie?
4. Call a snake population "far ahead" when it lies above the gap. Count these places, and add the four with no poison. Then turn the question round: at how many places does an average newt carry more than ten times the dose of the snake?
5. Draw the points on paper with steps of ten on both axes, and mark the state of each place. Do the snakes that are far ahead live close together?

*What could be wrong.* Some means rest on two, three or five newts. The mass of the snakes at two places is an estimate. And the gap is a line that you drew after you had seen the data.

*Next.* The paper sets its limits from the spread of the snakes and not from a gap. Compare your list with the ten filled points of @fig:e1-15-newt-snake-map.
:::

::: check chk:e1-15-three-things
A beetle has a strong jaw and eats a nut with a thick shell. Which three things must you show before you say that beetle and nut shaped each other? Which one could you test by looking at relatives of the nut that live where the beetle does not?
:::

::: check chk:e1-15-no-newt-ahead
Suppose that a new study found one place where newts carry a hundred times more poison than any snake there can stand. Would this show that the idea of an arms race is false? What would selection on the snakes do there?
:::

A predator eats, and its prey dies or gets away. Some enemies live in or on their victims, and they carry the contest much further. The next section has a virus and a bird.
