---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:m2-01-down-or-up {level=1 kind=context}
Say for each path whether it belongs to catabolism or to anabolism, and which carrier you expect it to fill or to empty.

1. A seed turns its oil into acetyl-CoA.
2. A cow makes the fat of its milk from acetyl-CoA.
3. A muscle turns glycogen into lactate.
4. A bacterium makes tryptophan from smaller molecules.
:::

::: exercise exr:m2-01-count-in-six-rows {level=1 kind=data}
Here are six rows of the data set `human-reactions` in short form. Protons are left out.

| What goes in | What comes out |
| --- | --- |
| alanine, 2-oxoglutarate | pyruvate, glutamate |
| pyruvate, NADH | lactate, NAD⁺ |
| glucose, ATP | glucose 6-phosphate, ADP |
| oxaloacetate, acetyl-CoA, water | citrate, coenzyme A |
| pyruvate, bicarbonate, ATP | oxaloacetate, ADP, phosphate |
| glutamate, NAD⁺, water | 2-oxoglutarate, NADH, ammonium |

1. Count for each molecule in how many rows it stands. Which ones stand in two or more?
2. Glucose stands in one row and pyruvate in three. Leave out ATP, ADP, NAD⁺, NADH and water, and draw the six rows as a small network. Which molecule would you remove to make it fall apart into the most pieces?
3. Why can six chosen rows not show what a usual metabolite is like?
:::

::: exercise exr:m2-01-bath-and-lake {level=1 kind=computation}
1. A bath holds 150 litres, and 10 litres a minute run in and out. Calculate the turnover time and the half-life of the water in it.
2. What share of the first water is left after half an hour?
3. You open the tap to 20 litres a minute, and the outflow rises to the same value. What happens to the level and to the turnover time?
:::

::: exercise exr:m2-01-sugar-lump {level=1 kind=computation}
A lump of sugar is 3.42 grams of sucrose, C₁₂H₂₂O₁₁, with a molar mass of \qty{342}{g/mol}.

1. How many moles of carbon dioxide come out when it is burned in full? What is their mass?
2. How many moles of oxygen gas are needed? Write the equation first.
3. Which mass of water is made? Check that the masses on both sides agree.
:::

::: exercise exr:m2-01-glucose-on-a-bicycle {level=2 kind=computation}
A person of 70 kilograms rides a bicycle. Suppose that the glucose in the blood stays at 4.0 grams, and that the flow through it is four times the value at rest, which is \qty{169}{mg/min}.

1. Calculate the turnover time of the blood glucose while riding.
2. The liver holds about 100 grams of glucose units as glycogen [@wasserman2009]. How long could it feed this flow, with nothing else to help?
3. The flow into the blood stops for some reason, and the muscles go on taking glucose out at the same speed. After which time is half of the blood glucose gone? Why is this another half-life than that of the marked molecules?
:::

::: exercise exr:m2-01-share-that-is-left {level=2 kind=derivation}
A steady pool of size $P$ has a flow $F$ through it, and it is well mixed. At time 0 all molecules in it are marked. The new ones are not.

1. Explain why the amount of mark $M$ changes by $-F M / P$ in a unit of time.
2. Show that $M(t) = P e^{-t/T}$ with $T = P/F$.
3. Show that half of the mark is gone at $T \ln 2$.
4. The mean time that a marked molecule still stays is the sum of all shares over time, $\int_0^\infty e^{-t/T}\,dt$. Calculate it. What is now a good name for $T$?
:::

::: exercise exr:m2-01-mouse-fat-again {level=2 kind=data}
Take the four means of the mice: 0.96, 0.63, 0.35 and 0.13 atom percent on days 0, 2, 4 and 6 [@schoenheimer1936].

1. Calculate for each step of two days which share of the mark was left at its end.
2. Calculate a half-life from each of the three steps.
3. Does the share stay the same from step to step? Name one biological reason and one reason of measurement why it need not.
4. The groups at the start ranged from 0.72 to 1.06. If the group of day 6 had started at 0.72, what would its half-life be?
:::

::: exercise exr:m2-01-how-many-rows {level=2 kind=estimation}
You do not have the computer. How many rows of the table must you draw by chance to know the share of ATP, about 0.106, to within 0.02? The uncertainty of a share $p$ from $n$ rows is about $\sqrt{p(1-p)/n}$. How many rows would you need to see that pyruvate, with 0.015, is rarer than ATP? Is it worth it to go to the full table?
:::

::: exercise exr:m2-01-where-is-the-mark {level=2 kind=context}
You give cells glucose with heavy carbon at one place only. Use @fig:m2-01-three-stages.

1. The mark is at carbon 1. In which of these do you find it: pyruvate, the carbon dioxide of stage 2, acetyl-CoA?
2. The mark is at carbon 3. The same question.
3. The mark is at carbon 4. How does pyruvate from this glucose differ from that of question 2?
4. A cell gives off marked carbon dioxide quickly from glucose with a mark at carbon 3, and slowly from glucose with a mark at carbon 1. What do you conclude?
:::

::: exercise exr:m2-01-only-an-exchange {level=2 kind=context}
A critic of 1936 writes: "No fat has moved. The deuterium atoms jumped from the fat to the water of the body, and that is all."

1. Which result would you expect in the egg of the evidence box if the critic were right?
2. Plan another test with fat that carries heavy carbon in place of deuterium. What would the critic expect, and what would Schoenheimer and Rittenberg expect?
3. The critic says next: "Then it is so in mice only." What do you answer?
:::

::: exercise exr:m2-01-map-without-hubs {level=3 kind=data}
Use the data set `human-reactions`. Leave out the ten names that stand in more than a hundred reactions. Then remove the twenty next most frequent names one after the other. After each one, count how many reactions have no name left on the side of what goes in or on the side of what comes out. Do the same with twenty names picked by chance. Draw both curves in one diagram. What does the difference say about the map, and what does it not say about a living cell?
:::

::: exercise exr:m2-01-measure-a-flow {level=3 kind=derivation}
Marked glucose drips into the blood of a volunteer at a constant small speed $f$. The body puts out unmarked glucose at the unknown speed $F$. After some hours the share $s$ of marked glucose in the blood no longer changes. Find $F$ from $f$ and $s$. Then find how long you must wait until $s$ is within 5 percent of its last value, for a pool with a turnover time of 24 minutes, and for one with 90 minutes. Why do such studies often begin with one larger dose at once?
:::

::: exercise exr:m2-01-your-own-crossroads {level=3 kind=context}
Choose a molecule that matters to you: caffeine, vitamin C, a smell, a medicine. Find it in Reactome, or in another free database of reactions. Write down each reaction in which it stands, with its enzyme and its room, and follow its carbon until you reach one of the four crossroads or the urine. Draw your path on one page in the style of this volume. Mark each arrow for which you found an experiment, and each for which you found only the word of the database.
:::
