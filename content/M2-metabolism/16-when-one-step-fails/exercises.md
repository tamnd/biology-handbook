---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:m2-16-which-pool-rises {level=1 kind=context}
For each block name one substance that rises and one that falls. Use the maps of the earlier chapters.

1. In liver cells glucose 6-phosphate cannot lose its phosphate.
2. Pyruvate cannot be turned into acetyl-CoA.
3. Fatty acids cannot enter the mitochondria.
4. The urea cycle stops at its first step.
:::

::: exercise exr:m2-16-read-the-halo {level=1 kind=data}
On a tray after one night the discs with known amounts look like this. The numbers are made up.

| Phenylalanine, mg in a decilitre | 2 | 4 | 8 | 12 |
| --- | --- | --- | --- | --- |
| Width of the halo, mm | 0 | 10 | 16 | 20 |

1. Baby A has a halo of 13 mm. Estimate the amount.
2. Baby B has no halo. What can you say about the amount?
3. Baby C has a halo of 24 mm. Why should you not extend the line? What would you do next?
:::

::: exercise exr:m2-16-three-rows {level=1 kind=computation}
Use the table of @lab:m2-16-one-in-how-many.

1. Calculate the share of right calls for MCAD, for VLCAD, and for methylmalonic and propionic acidaemia.
2. The programme tested 1,000,334 babies. How many babies in 100,000 were called back although they had no condition?
:::

::: exercise exr:m2-16-sugar-for-ten-millimoles {level=1 kind=computation}
A bacterium without oxygen needs 10 millimoles of ATP. It gets ATP only on the way from glucose to pyruvate.

1. How many grams of glucose does it need with glycolysis, and how many with the Entner-Doudoroff path?
2. *Zymomonas mobilis* uses the second. What does that mean for the speed at which it must take up sugar, and for the ethanol that it makes?
:::

::: exercise exr:m2-16-half-the-tap {level=2 kind=derivation}
Use @mod:m2-16-two-exits with $a = 0.95$ and $b = 0.05$ for each hour. The substance is an invented one.

1. The main way is closed. By what factor does the pool rise if the inflow stays the same?
2. Show that a block that leaves the share $r$ of $a$ makes the pool rise by $(a + b)/(r a + b)$.
3. Calculate this for $r = 0.5$ and for $r = 0.05$. What does the first tell you about carriers?
4. The main way is closed. To which share must the inflow fall if the pool is to be three times the usual one?
5. Name two things of a real child that this model leaves out.
:::

::: exercise exr:m2-16-how-many-carriers {level=2 kind=estimation}
One newborn in 23,930 has phenylketonuria.

1. Take it that parents meet by chance with respect to this gene. Then the share of newborns with two altered copies is $q^2$, where $q$ is the share of altered copies. Estimate $q$.
2. What share of people are carriers?
3. What goes wrong if you put a country with 1 in 4,500 and one with 1 in 125,000 together?
:::

::: exercise exr:m2-16-formula-for-the-share {level=2 kind=derivation}
A share $p$ of all babies has a condition. The test finds the share $s$ of these, and it is wrong for the share $f$ of the others.

1. Show that the positive predictive value is
$$ \frac{s p}{s p + f (1 - p)}. $$
2. The condition is rare, and $s \approx 1$. Show that the value is one half when $f \approx p$.
3. A laboratory wants nine right calls out of ten for a condition of one in 100,000. How small must $f$ be?
:::

::: exercise exr:m2-16-before-and-after {level=2 kind=data}
Sweden brought in a second test on the same card for two groups at a certain date [@sorensen2020]. The file `second-test.csv` has these numbers.

| Group | When | Babies | Called back | Has it |
| --- | --- | --- | --- | --- |
| methylmalonic and propionic acidaemia | before | 706,543 | 139 | 47 |
| methylmalonic and propionic acidaemia | after | 293,791 | 26 | 16 |
| homocystinuria | before | 706,543 | 13 | 1 |
| homocystinuria | after | 293,791 | 2 | 2 |

1. Calculate the share of right calls in each row.
2. Calculate the false calls for each 100,000 babies in each row.
3. "For homocystinuria the test is now right every time." What do you say?
4. Why is this comparison weaker than one in which each card is read in both ways?
:::

::: exercise exr:m2-16-three-muscles {level=2 kind=data}
Three people squeeze a bulb for a minute. Blood from the arm is measured before and after. The values are made up, in millimoles in a litre.

| Person | Lactate before | Lactate after | Pyruvate before | Pyruvate after | With glucose into a vein |
| --- | --- | --- | --- | --- | --- |
| A | 1.0 | 0.9 | 0.08 | 0.07 | squeezes longer |
| B | 1.0 | 1.2 | 0.08 | 0.60 | no change |
| C | 1.0 | 0.9 | 0.08 | 0.07 | no change |

1. Where on the map does the block stand in each of them? Say how sure you are.
2. Which one measurement more would you like for C?
3. Why must a fourth person, without a block, squeeze too?
:::

::: exercise exr:m2-16-ask-the-mother {level=2 kind=context}
In October 1952 phenylalanine was put back into the food of a child, and her mother was not told.

1. Name two reasons of the doctors, one about the disease and one about the observer.
2. Plan a test that answers the same question today. Who must know what, and who must agree?
3. Which result would make you stop the test at once?
:::

::: exercise exr:m2-16-where-are-the-relatives {level=2 kind=data}
A bacterium has a path of four steps, A to E. For each enzyme you know its nearest relative in the same cell. The data are made up.

| Step | Nearest relative | Same amino acids |
| --- | --- | --- |
| A to B | an enzyme that breaks down a sugar | 41 percent |
| B to C | an enzyme that makes a fatty acid | 38 percent |
| C to D | the enzyme of step D to E | 45 percent |
| D to E | the enzyme of step C to D | 45 percent |

1. Which steps speak for Horowitz and which for Jensen?
2. Can the pair in the last two rows be explained by Jensen's idea too?
3. What else would you want to know about the pair?
:::

::: exercise exr:m2-16-nine-changes-in-time {level=2 kind=estimation}
AtzA and TriA differ in nine of 475 places. Many proteins change at about one place in a thousand in a million years.

1. Two chains part, and both go on changing at this rate. How long does it take until they differ in nine places?
2. Atrazine is some seventy years old. Give two explanations that fit your result.
3. Which finding would help you to choose?
:::

::: exercise exr:m2-16-one-breath-in-a-spoon {level=2 kind=estimation}
A person in London breathed out once, in 1908. How many carbon atoms of this breath are in a gram of sugar that a leaf makes today?

Use half a litre of air with 4 percent carbon dioxide, 25 litres for a mole of gas, and 886 billion tonnes of carbon in the air (@est:m2-01-carbon-of-the-air). Take it that the breath has mixed with all the air and that nothing else was added or taken away.
:::

::: exercise exr:m2-16-choose-five {level=3 kind=data}
You sit on the committee of a country with 100,000 births in a year. It can pay for five groups of conditions.

1. Open `recalls.csv`. For each group calculate the expected number of children found and of false calls in ten years.
2. Set up rules for a choice before you look at the names. What counts besides the numbers?
3. Choose five and defend them on one page. Say who is worse off through your choice.
:::

::: exercise exr:m2-16-another-block {level=3 kind=context}
Choose another inborn error of metabolism that has a patient organisation.

1. Draw the blocked step with two steps before it and two after it. Predict what rises and what falls. Then look it up in a source that you can name.
2. Mark the places of @cmp:m2-16-where-help-enters where help enters today.
3. Read what people with the condition have published about their lives. Write down one thing that your drawing could not have told you.
:::
