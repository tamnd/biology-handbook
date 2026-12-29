---
title: Exercises
---

One star is a short problem, two stars take a page, and three stars ask you to bring several ideas together. Where a problem gives made-up numbers, it says so.

::: exercise exr:m1-14-name-the-kind {level=1 kind=context}
Name the kind of blocker for each description: competitive, uncompetitive, non-competitive or irreversible.

1. The greatest rate is as before, but you need five times more substrate for half of it.
2. After dilution by a thousand and an hour of waiting the enzyme is as blocked as before.
3. At each concentration of the substrate the rate is 40 % of the rate without the blocker.
4. At low substrate you see nothing. At high substrate the rate is far too low.
:::

::: exercise exr:m1-14-rescue {level=1 kind=computation}
Succinate dehydrogenase from heart holds succinate with a constant of \qty{355}{μmol/L} and malonate with \qty{14.8}{μmol/L}. A tube has \qty{148}{μmol/L} of malonate.

1. By what factor does the apparent constant for succinate rise?
2. How much succinate do you need for half of the greatest rate?
3. How much for 90 % of it?
:::

::: exercise exr:m1-14-fill-the-bag {level=1 kind=computation}
Fill the bag of beans for an enzyme with $[\text{S}] = 2\,K_\mathrm{M}$ and a competitive blocker at $3\,K_\mathrm{i}$. Start with 10 white beans.

1. How many red and black beans go in?
2. What share of draws is red?
3. How many of 40 draws do you expect to be red?
:::

::: exercise exr:m1-14-stomach-and-platelet {level=1 kind=context}
A cell of the stomach wall and a platelet meet the same aspirin. After a day the cell makes prostaglandins again, and the platelet makes none of its signal. Why do they differ?
:::

::: exercise exr:m1-14-count-molecules {level=1 kind=estimation}
In a dish, \qty{25}{nmol/L} of indinavir was enough to stop the spread of HIV among cells [@dorsey1994]. Take a cell with a volume of \qty{1}{pL}, which is $10^{-12}$ litres, and suppose that the inside has the same concentration as the outside. How many molecules of indinavir are in the cell? Take $6\times10^{23}$ molecules in a mole.
:::

::: exercise exr:m1-14-wall-comes-back {level=1 kind=computation}
Penicillin-binding protein 5 loses its penicillin with a half-life of about 10 minutes. All of it is blocked, and then the free penicillin is washed away.

1. What share works again after 30 minutes?
2. What share would work after 30 minutes if the half-life were 5 hours?
3. Which of the two enzymes does a dividing cell miss more?
:::

::: exercise exr:m1-14-read-the-table {level=2 kind=data}
The table has made-up numbers. An enzyme was measured with no blocker and with \qty{4}{μmol/L} of a new substance. Rates are in μmol/L in a minute.

| Substrate (µmol/L) | Rate, no blocker | Rate with the substance |
| --- | --- | --- |
| 1 | 16.7 | 6.2 |
| 2 | 28.6 | 11.8 |
| 5 | 50.0 | 25.0 |
| 10 | 66.7 | 40.0 |
| 20 | 80.0 | 57.1 |
| 50 | 90.9 | 76.9 |

1. Calculate the share that is left for the first and the last line. Which kinds of blocker does this rule out?
2. The greatest rate is 100 with and without the substance. Read $K_\mathrm{M}$ from the second column.
3. Which substrate would give a rate of 50 with the substance? Use one line of the table and @eq:m1-14-competitive.
4. Calculate $K_\mathrm{i}$.
:::

::: exercise exr:m1-14-half-rate {level=2 kind=derivation}
The concentration of a blocker that halves the rate depends on the kind of blocker and on the substrate.

1. Start from @eq:m1-14-competitive and derive $[\text{I}] = K_\mathrm{i}(1 + [\text{S}]/K_\mathrm{M})$ for half of the rate.
2. Do the same for a non-competitive blocker.
3. Do the same for an uncompetitive one.
4. A paper gives only "half of the rate at 3 µmol/L". For which of the three kinds do you know $K_\mathrm{i}$ from this?
:::

::: exercise exr:m1-14-hiv-variant {level=2 kind=data}
A laboratory measured two forms of the HIV protease at \qty{37}{°C} and pH 5.0 [@maseko2019]. The last column is the concentration of indinavir that halved the rate.

| Enzyme | $K_\mathrm{M}$ (µmol/L) | $k_\mathrm{cat}$ (1/s) | Half rate (nmol/L) |
| --- | --- | --- | --- |
| common form | 128.6 | 1.067 | 3.44 |
| variant | 198.0 | 0.446 | 33.56 |

1. Calculate the efficiency $k_\mathrm{cat}/K_\mathrm{M}$ of both, and their ratio.
2. How many times more indinavir does the variant need?
3. Which form would you expect to win in a person who takes no medicine, and why?
4. What do the numbers say about a medicine that is present, but at too low a concentration? Compare the two forms at \qty{50}{nmol/L} of indinavir. The share that is left is $1/(1 + [\text{I}]/h)$, with $h$ from the last column.
:::

::: exercise exr:m1-14-new-mushroom {level=2 kind=context}
A broth of a mushroom slows an enzyme to one fifth. You have the enzyme, its substrate, a way to measure the rate, and as much broth as you like.

1. The effect may come from acid in the broth, or from something that disturbs the measurement and not the enzyme. Give a control for each.
2. Plan the experiment that tells whether the blocker lets go of the enzyme.
3. Plan the experiment that tells competitive, uncompetitive and non-competitive apart. How many concentrations of substrate do you use, and where do they lie?
4. Which result would make you say "I do not know yet"?
:::

::: exercise exr:m1-14-platelet-days {level=2 kind=data}
The table has made-up numbers in the manner of the experiment of Roth and Majerus. A person took aspirin on day 0. The uptake of radioactive aspirin by the platelets is given as a share of the uptake before.

| Day | 1 | 2 | 4 | 6 | 8 | 10 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Uptake (%) | 0 | 1 | 23 | 46 | 71 | 93 | 100 |

1. Draw the points and a straight line through days 2 to 10.
2. How many percent come back in a day? What life of a platelet follows from it?
3. Why is the line straight, and not a curve as in the decay of a radioactive element?
:::

::: exercise exr:m1-14-newspaper {level=2 kind=context}
A newspaper writes: "Statin cuts heart attacks by a third. Everyone should take one." In the trial of @ev:m1-14-four-thousand 28.0 % of the people without the statin and 19.4 % of those with it had a major heart event.

1. Is the first sentence right?
2. A made-up group of healthy people has a risk of 1.5 % in the same time. Suppose that the relative change is the same. How many in 1,000 are spared an event?
3. Name two things that you need to know before you could judge the second sentence.
:::

::: exercise exr:m1-14-other-scissors {level=2 kind=data}
Larvae from ordinary tobacco have a gut activity of 100 units, and an inhibitor of the leaf can block 78 % of it. Larvae from plants with much inhibitor made 2.5 times as much of the activity that the inhibitor cannot block.

1. How many units keep working in a larva from ordinary tobacco when it comes to a leaf with much inhibitor?
2. How many in a larva that has changed over?
3. A breeder wants a plant that keeps its protection. Suggest one idea and one test of it.
:::

::: exercise exr:m1-14-flow-limit {level=3 kind=derivation}
An enzyme in the middle of a pathway has to carry a flow $f$, given as a share of its greatest rate. Write $i$ for $[\text{I}]/K_\mathrm{i}$.

1. For a competitive blocker, find how much substrate stands in front of the enzyme when the flow is steady.
2. For a non-competitive and for an uncompetitive blocker, find the largest $i$ at which the flow can still be carried.
3. Put in $f = 0.8$ and $i = 2$, and say in words what happens in the three cases.
4. Blocking an enzyme that has much capacity to spare often has little effect on a cell. Explain this with your result of part 2.
:::

::: exercise exr:m1-14-design-from-top {level=3 kind=context}
An enzyme of a made-up parasite takes a water molecule and adds it to a flat carbon with a double-bonded oxygen in a small ring. The ring opens. People do not have this enzyme.

1. Sketch the substrate at the carbon, and the halfway stage.
2. Propose a stable group for this place, and say which bond must not open.
3. Your molecule blocks the enzyme in a tube with $K_\mathrm{i}$ = \qty{2}{nmol/L}. Name four things that you still have to show before it could help a person.
4. After a year a parasite appears that your molecule does not stop. Give three different changes that could explain it, and one experiment for each.
:::
