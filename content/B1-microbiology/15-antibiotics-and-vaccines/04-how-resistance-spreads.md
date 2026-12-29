---
title: How resistance spreads
---

On 28 December 1940 a letter from Oxford stood in the journal *Nature*. Edward Abraham and Ernst Chain had broken up cells of *E. coli* and mixed the clear juice with penicillin. The penicillin was destroyed. Penicillin without the juice kept its strength, and so did penicillin with juice that had been heated. So the bacteria had an enzyme that takes the medicine apart, and they named it penicillinase [@abraham1940].

Look at the date. Albert Alexander became the first patient six weeks *later*. The enzyme cannot have been an answer to the use of penicillin, because nobody had used it yet.

## Older than medicine

Moulds and soil bacteria have made antibiotics for a time that nobody can count in years of people. The mould itself must live with its own product. In 2011 a group read DNA from soil in the Yukon that had been frozen for 30,000 years. It held genes against penicillins, tetracyclines and vancomycin [@dcosta2011].

::: definition def:b1-15-resistance (Resistance) {lean="none: a term of medicine"}
[[antibiotic-resistance>|Antibiotic resistance]] is the ability of bacteria to grow at a concentration of an antibiotic that stops other bacteria of their kind, and to pass this on to their descendants.
:::

It is the bacteria that are resistant, and not the person. And there is no wish in it. A cell does not notice the danger and look for a way out. Volume G1 showed it with two experiments: Luria and Delbrück counted mutants that were there before the virus came [@luria1943], and the Lederbergs found cells that withstood streptomycin and that had never met it [@lederberg1952].

What the medicine does is something else. It takes away the others.

## A race with made-up numbers

A crowd of bacteria has 1,000 million sensitive cells and 10 resistant ones. The medicine comes. Suppose the sensitive cells fall to a tenth in each hour, and the resistant ones double in each hour. @cmp:b1-15-race follows both.

::: compare cmp:b1-15-race (The race, hour by hour, with made-up numbers)
| | Sensitive | Resistant | Resistant among all |
| --- | --- | --- | --- |
| hour 0 | 1,000,000,000 | 10 | 1 in 100 million |
| hour 2 | 10,000,000 | 40 | 4 in a million |
| hour 4 | 100,000 | 160 | 2 in a thousand |
| hour 6 | 1,000 | 640 | 39 in 100 |
| hour 8 | 10 | 2,560 | nearly all |
| hour 10 | 0 or 1 | 10,240 | all |
:::

Whoever counts the cells sees them fall for six hours, by a factor of about 600,000. It looks like a full success. After six and a half hours the number turns and rises again (@fig:b1-15-selection-strip). No cell has changed. The crowd has.

::: figure fig:b1-15-selection-strip {fig=b1-15-selection-strip width=1 alt="Panel a: four round dishes in turn. The first has many pale dots and two dark ones, in the second most pale dots are gone, the third has only the two dark dots, the fourth is full of dark dots. Panel b: number of cells in powers of ten against hours from 0 to 12. The line of the sensitive cells falls from ten to the ninth to one at 9 hours, the line of the resistant cells rises from 10. Their sum is lowest, about 1,200, at 6.5 hours."}
Selection. (a) The dishes in turn: before, at the start of the medicine, later, much later. Pale dots are sensitive cells, dark dots are resistant ones. (b) The numbers of the table. The thick line is the sum, which is all that a count shows. A model with made-up numbers.
:::

In a real patient there is a third player that the table leaves out, the immune system. White blood cells can often finish the last hundreds of cells. That is why most treatments succeed though resistant cells may be there, and why the race is lost more often in people whose defence is weak.

::: evidence ev:b1-15-chickens (Does the use of an antibiotic select resistant bacteria outside the laboratory?)
*Question.* Farm animals get small amounts of an antibiotic in their feed. Does it change the bacteria in them, and in the people of the farm?

*Prediction.* If the use selects, resistant bacteria rise first in the animals that get it and later in people who live with them. If they rise by chance, animals and people without the feed show the same.

*Method.* In the 1970s Stuart Levy and co-workers gave chickens on a farm feed with tetracycline [@levy1976].

*Control.* Other chickens got the same feed without it, and neighbours of the farm gave samples like the farm family.

*Result.* Within one week nearly all gut bacteria of the treated chickens were resistant. In the fifth and sixth month 31 of 100 weekly samples of the people on the farm were mostly resistant, and 7 of 100 of the neighbours.

*Rules out.* That the change came over the whole region at the same time.

*Open.* How much of the resistance in hospitals comes from farms. One farm cannot say it.
:::

## Four ways, and a road between cells

All known ways of resistance hit one of the steps that the medicine needs: it must get in, stay whole, and find its target [@blair2015].

::: remark rem:b1-15-four-ways (Four ways to withstand an antibiotic)
Resistant bacteria (1) destroy or change the medicine, (2) change or cover the target, (3) keep the medicine out, or (4) pump it out again.
:::

The enzyme of Abraham and Chain is the first way. A mutation can bring the second way, with one changed letter in the gene of a target. But most resistance in hospitals did not arise in the patient. The cell got the gene ready-made from another cell, often on a *plasmid*, a small ring of DNA that goes over when two cells touch. Chapter 9, Genes of microbes, shows this road. One ring can carry genes against five or six medicines. Then the use of any one of them selects for all.

## How large is the harm?

You often read a sentence like "resistance kills 1.27 million people a year". Where does such a number come from? A death certificate hardly ever says "resistance". A large group of scientists collected data of hospitals and laboratories from 204 countries and filled the gaps with models. They ask two questions, and the answers differ by a factor of four.

*Attributable.* Suppose each infection with resistant bacteria were one with sensitive bacteria. How many people would still be alive? *Associated.* Suppose these infections had not happened at all. How many then?

@fig:b1-15-burden has the answers for two years, each from its own study [@murray2022; @gbd2024amr].

::: figure fig:b1-15-burden {fig=b1-15-burden width=1 alt="A chart with four horizontal bars of uncertainty on a scale from 0 to 7 million deaths a year. Attributable to resistance: 2019 a point at 1.27 with a bar from 0.91 to 1.71, 2021 a point at 1.14 with a bar from 1.00 to 1.28. Associated with resistance: 2019 a point at 4.95 with a bar from 3.62 to 6.57, 2021 a point at 4.71 with a bar from 4.23 to 5.19."}
Deaths with resistant bacteria in the world, in millions a year. The points are the estimates and the lines are the intervals of 95 in 100. The two years come from two studies. Data of the Antimicrobial Resistance Collaborators 2022 and of the GBD 2021 study, 2024.
:::

Read the lines and not only the points. The point for 2021 lies below that for 2019, but the lines cover each other. Nobody can say from this that the harm fell. There is also a reason to be careful: in 2020 and 2021 there were fewer other infections, since people kept apart because of COVID-19. The widest gaps in the data are in the countries where the harm is probably greatest, for few laboratories there test bacteria at all.

## What follows for one person

An antibiotic that was not needed helps nobody and selects all the same, in the many harmless bacteria that the person carries. Volume F12 showed the study: after a course, resistant bacteria are more common in that person for months [@costelloe2010]. So the rules are short. Ask a doctor whether you need one. Do not ask for one against a cold. Take it as the doctor says, and finish or stop only as the doctor says. Never take what is left over, and never share.

How long a course should be is an open question again. For several illnesses a shorter one has turned out to work as well as a long one [@llewelyn2017]. For others the mice of @sec:a-mould-on-a-forgotten-plate give the warning. So the answer differs from illness to illness, and the doctor gives it.

::: lab lab:b1-15-beans-and-dice (A dish of beans and a medicine of dice) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=5 people=none control="the same beans and the same dice, but both colours are taken away on the same throws"}
*Question.* Does a medicine that hits most of the cells change the rest of the crowd, though no cell ever changes?

*Your prediction.* You begin with 2 red beans among 20. How many of 20 are red after three rounds of the medicine?

::: safety
Raw kidney beans are poisonous to eat, and small beans and dice can choke a small child. Keep children and pets away from the table. Do not eat the beans afterwards. Put them in a closed jar with a label for the next time, or into the waste.
:::

*You need.* About 60 white and 60 red dried beans of the same size, some dice, a cup that you cannot see through, and paper.

*Steps.*

1. Put 18 white beans (sensitive) and 2 red ones (resistant) on the table.
2. *The medicine.* Throw a die for each bean. A white bean is taken away on 1, 2, 3 or 4. A red bean is taken away only on 1.
3. *The growth.* Each bean that is left gets a second one of its colour. Do this again until there are at least 20.
4. *Room for twenty.* Put all of them into the cup, shake, and draw 20 without looking. Write down how many are red.
5. Do steps 2 to 4 three times in all. This is one run. Do five runs, each from step 1.
6. *The control.* Do five runs in which a red bean too is taken away on 1, 2, 3 or 4.

*From counts to an answer.* Write the five last counts of the medicine and the five of the control in two rows. Take the mean of each row, and give the smallest and the largest count beside it. We ran the game many times on a computer. With the medicine the mean of five runs lies between 9 and 16 red beans in nine cases of ten. In the control it lies between 0 and 5.

*What could be wrong.* In about 1 run of 25 the red beans die out under the medicine as well, for two beans are few. In the control one run may end with many red beans, and that is chance and no selection. This is why one run is not enough. And real bacteria differ by far more than 4 against 1.
:::

We have not done this lab ourselves with beans yet. If a step does not work, tell us.

Fleming saw it coming. In his Nobel lecture of 1945 he warned that too little penicillin leaves alive the microbes that withstand it, and that they go on to the next person [@fleming1945].

::: check chk:b1-15-who-is-resistant
A neighbour says: "I took so many antibiotics that my body got used to them." What is right in that, and what is wrong?
:::

::: check chk:b1-15-half-the-points
A newspaper writes: "From 2019 to 2021 deaths from resistance fell by a tenth." Use @fig:b1-15-burden to answer in three sentences.
:::
