---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:m2-06-put-in-order {level=1 kind=context}
Eight cards have fallen on the floor: fumarate, citrate, succinyl-CoA, malate, isocitrate, oxaloacetate, succinate, 2-oxoglutarate.

1. Put them in the order of the ring, beginning with the product of the first step.
2. Write the number of carbon atoms on each card, without coenzyme A.
3. Between which cards do you write CO₂, NADH, FADH₂ and GTP?
:::

::: exercise exr:m2-06-one-breath {level=1 kind=estimation}
Suppose that one quiet breath is half a litre and that 4 % of it is carbon dioxide. How many molecules of carbon dioxide land on the window with one breath? Use 22.4 litres for a mole. About how many turns of the ring made them, if the fuel was fat?
:::

::: exercise exr:m2-06-minced-muscle {level=1 kind=data}
Here is the table of 1937 [@krebs1937]. It gives microlitres of oxygen taken up since the start.

| Minutes | Without citrate | With 3 µmol of citrate |
| --- | --- | --- |
| 30 | 645 | 682 |
| 60 | 1,055 | 1,520 |
| 90 | 1,132 | 1,938 |
| 150 | 1,187 | 2,080 |

1. Work out the extra uptake for each time.
2. Burning the citrate once would take 302 microlitres. From which time on is the extra uptake larger?
3. How fast did each flask breathe between 90 and 150 minutes, in microlitres a minute? Compare with the first 30 minutes.
:::

::: exercise exr:m2-06-count-the-electrons {level=1 kind=computation}
One glucose burned to carbon dioxide gives up 24 electrons.

1. How many of them go to NAD⁺ in glycolysis, how many at the pyruvate dehydrogenase complex, and how many in the ring?
2. One molecule of oxygen takes four electrons. How many molecules of oxygen are needed?
3. Which share of the electrons is collected by the ring?
:::

::: exercise exr:m2-06-which-helper {level=1 kind=context}
Name the helper or helpers of the pyruvate dehydrogenase complex that fit, and the vitamin behind each.

1. It holds an electron pair when carbon dioxide leaves.
2. It swings.
3. It leaves with the acetyl group.
4. They pass two electrons on, one after the other.
:::

::: exercise exr:m2-06-count-oxaloacetate {level=2 kind=computation}
For malate and oxaloacetate at pH 7, $K = 5.5 \times 10^{-6}$. Suppose that the matrix has \qty{0.5}{mmol/L} of malate.

1. Let there be ten NAD⁺ for each NADH. How much oxaloacetate is there at equilibrium?
2. A small mitochondrion has a matrix of one cubic micrometre, $10^{-15}$ litres. How many molecules of oxaloacetate is that?
3. NADH piles up until there is one NADH for each NAD⁺. How many molecules now?
4. What does this mean for the first step of the ring?
:::

::: exercise exr:m2-06-first-carbon-of-glucose {level=2 kind=derivation}
Glucose is marked at carbon 1. Use the proposition.

1. Write the share of the mark that has left as carbon dioxide after $n$ turns, for $n \ge 2$.
2. After how many turns is less than one percent of it left in the ring?
3. Do the same for a mark at carbon 2 and at carbon 3.
:::

::: exercise exr:m2-06-behind-the-stone {level=2 kind=data}
A made-up experiment in the style of 1937. Each flask holds minced muscle with malonate. The last column is the succinate after an hour.

| Flask | Added | Succinate in µmol |
| --- | --- | --- |
| A | nothing | 1 |
| B | 10 µmol citrate | 9 |
| C | 10 µmol oxaloacetate, and pyruvate | 8 |
| D | 10 µmol oxaloacetate, and nothing that gives acetyl groups | 1 |

1. Which flask can a straight line from citrate to oxaloacetate explain, and which not?
2. What does flask D tell you about the step that closes the ring?
3. Somebody says that in flask C oxaloacetate went straight back to succinate, by way of malate and fumarate. Which flask speaks against it, and why?
:::

::: exercise exr:m2-06-gas-in-gas-out {level=2 kind=computation}
1. Write the balanced equation for the full burning of glucose, C₆H₁₂O₆, and of palmitic acid, C₁₆H₃₂O₂.
2. For each one, divide the carbon dioxide given off by the oxygen taken up.
3. A volunteer takes up 100 litres of oxygen and gives off 80 litres of carbon dioxide. If only these two fuels were burned, which share of the oxygen went to glucose?
:::

::: exercise exr:m2-06-carbon-of-a-year {level=2 kind=estimation}
Section 1 gives 140 to 260 grams of carbon breathed out in a day. Suppose that a person of 70 kilograms is 18 % carbon. How many times in a year does the person breathe out as much carbon as the whole body holds? Is every carbon atom of the body new after a year? (Think of Chapter 1.)
:::

::: exercise exr:m2-06-glove-and-fork {level=2 kind=context}
1. Your right hand holds a plain fork. How does your hand give the two sides of the fork different places?
2. Explain to somebody who has not read this chapter how an enzyme can always choose the same arm of citrate. Use at most four sentences.
3. Why does the same argument not help for free succinate? Try to turn it.
:::

::: exercise exr:m2-06-a-leaking-ring {level=3 kind=derivation}
Give the model a side road. At the end of each turn a share $x$ of the oxaloacetate leaves the ring for good, with its marks.

1. Show that the share $1 - x$ of a carbonyl label leaves as carbon dioxide.
2. Show that for a methyl label this share is $(1-x)^2/(1+x)$.
3. Test both for $x = 0$ and $x = 1$.
4. For small $x$, how much faster does the second share fall than the first?
:::

::: exercise exr:m2-06-fit-the-volunteers {level=3 kind=data}
Use the formulas of the last exercise and the numbers of @ev:m2-06-two-marked-acetates.

1. Find $x$ for the volunteers from the carbonyl label. Predict the methyl label, and compare it with the measured value and its standard error.
2. Do the same for the dogs.
3. The model fits one case better than the other. Name two things that the model leaves out.
4. Carbon dioxide itself stays in the body for a while as bicarbonate. How would this change $x$?
:::

::: exercise exr:m2-06-the-long-run {level=3 kind=computation}
Now every acetyl group that enters is marked at the methyl carbon, turn after turn. No carbon leaves by a side road.

1. Let $m$ be the number of marks on the two middle carbons of oxaloacetate, and $e$ the number on its two ends. Show that one turn gives $m' = 1 + m/2$ and $e' = m/2$.
2. Start with $m = e = 0$ and go through five turns, by hand or with a small program. Where do the numbers go?
3. Do the same for acetyl groups that are marked at the carbonyl carbon.
4. An oxaloacetate that leaves for glucose loses one end carbon on the way. Compare the marks that reach glucose in the two cases, and compare your ratio with the 0.291 and 0.074 that were measured in the glucose of volunteers [@pouteau1998].
:::

::: exercise exr:m2-06-play-the-ring {level=3 kind=context}
Play the ring with a class or with friends. Four people are oxaloacetate and hold hands in a row. Two more, with red and black scarves, are an acetyl group.

1. Write the stage directions for one turn: who joins where, who leaves, and what the row does at succinate.
2. Play three turns, and draw the row after each. Which moment decides whether the red scarf leaves in the third turn?
3. Write down what your play shows wrongly.
:::
