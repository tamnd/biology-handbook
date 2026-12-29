---
title: Thirty, not thirty-eight
---

Ask somebody who learnt biology in the 1980s how many ATP come out of one glucose. The answer comes at once, like a phone number: 38. Some say 36. Ask a student of today, and you hear 30 or 32. The sugar has not changed, and neither has the mitochondrion. So what did?

## Which electrons are they?

First make sure that no electron is missing. Chapter 3, Carriers of electrons, showed how to count what each carbon atom gives on its way to carbon dioxide.

::: example ex:m2-07-which-carbon-gave (Which carbon gave how many electrons?)
In carbon dioxide carbon has the oxidation number +4.

*Carbon 1* of glucose is the carbon of an aldehyde, +1. It gives $4 - 1 = 3$ electrons.

*Carbons 2, 3, 4 and 5* each hold one OH and one H, which makes 0. Each gives 4 electrons, so together they give $4 \times 4 = 16$.

*Carbon 6* is a CH₂OH group, −1. It gives $4 + 1 = 5$ electrons.

*Together.* $3 + 16 + 5 = 24$ electrons, or 12 pairs. Each pair needs a carrier, so we look for 12 carriers. Each O₂ takes four electrons, so $24/4 = 6$ molecules of oxygen are used, as the equation of burning says.

*When do they come?* Carbons 3 and 4 leave as carbon dioxide before the cycle starts. Carbons 2 and 5 leave in the second turn, and carbons 1 and 6 from the third turn on (Chapter 6, The citric acid cycle).
:::

Now find the twelve carriers. Glycolysis fills 2 NADH in the cytosol. Two pyruvates fill 2 more on the way to [[acetyl-coa|acetyl-CoA]]. Two turns of the cycle fill 6 NADH and 2 FADH₂. That makes $2 + 2 + 6 + 2 = 12$. All are there.

## Fill in the table

::: check chk:m2-07-fill-the-table
Copy this table and fill in the empty places.

| Where the carrier is filled | Carrier | Number | Protons for each | Protons |
| --- | --- | --- | --- | --- |
| glycolysis, in the cytosol | NADH | 2 | ? | ? |
| pyruvate to acetyl-CoA | NADH | ? | 10 | ? |
| citric acid cycle | NADH | ? | 10 | ? |
| citric acid cycle | FADH₂ | ? | 6 | ? |
| all together | | 12 | | ? |

Then divide the sum by 4. Last, add the ATP that is made without the chain: 2 in glycolysis and 2 in the cycle, where GTP counts as ATP. For the question mark in the first row, try 10 first, and then 6.
:::

Why try two values? NADH made in the cytosol cannot get through the inner membrane. Its electrons must be handed over, and Section 5 shows two ways. One of them delivers the electrons as NADH in the matrix, worth 10 protons. The other delivers them to ubiquinone, as FADH₂ does, worth 6. So the table has two answers.

::: proposition prop:m2-07-thirty-or-thirty-two (Thirty or thirty-two)
Suppose that the electrons of each NADH in the matrix move 10 protons out, that the electrons of each FADH₂ move 6, and that 4 protons come back for each ATP. Suppose that no proton leaks and that the protons pay for nothing else. Burn one glucose with 8 NADH and 2 FADH₂ filled in the matrix, 2 NADH filled in the cytosol, and 4 ATP made without the chain.

Then the glucose gives 32 ATP when the electrons from the cytosol enter as NADH, and 30 ATP when they enter as FADH₂.
:::

::: proof
Count the protons that go out. The carriers filled in the matrix give the same sum in both cases:
$$8 \times 10 + 2 \times 6 = 92.$$
The 2 NADH of the cytosol add 10 protons each in the first case and 6 each in the second:
$$92 + 2 \times 10 = 112, \qquad 92 + 2 \times 6 = 104.$$
No proton leaks and none is used for another purpose, so all of them come back through the making of ATP, 4 for each. That gives
$$\frac{112}{4} = 28, \qquad \frac{104}{4} = 26.$$
Four ATP were made without the chain. So the sums are $28 + 4 = 32$ and $26 + 4 = 30$.
:::

A proof like this checks the counting and not the cell. That a mitochondrion moves 10 protons is known from the bench, with the uncertainty of the bench.

::: simulation sim:m2-07-yield (How many ATP from one glucose?) {sim=yield}
The program `yield` counts protons. The respiratory chain moves 10 for one NADH and 6 for one FADH₂. With 4 protons for one ATP, these carriers give 2.5 and 1.5 ATP. One glucose then gives 32 ATP with the malate-aspartate shuttle and 30 with the glycerol 3-phosphate shuttle. The old whole numbers 3 and 2 give 38 and 36. The program also counts from the ring of the ATP synthase, which has 8 parts in cattle [@watt2010]. One full turn takes 8 protons and makes 3 ATP, and 1 more proton for each ATP pays for transport. That is 8/3 + 1 = 3.67 protons for one ATP, and not 4. The yield is then 34.55 or 32.36 ATP. The program prints both results and does not choose between them, because the 10, the 6 and the 1 are models too. It writes its tables to `sims/M2/yield/out/`.

*What it leaves out.* These numbers are the most that the counts permit. In a cell the gradient also does other work, such as taking phosphate and pyruvate into the matrix. Some of the glucose is used to build and gives no ATP in this way.

*What to change.* In the folder `sims`, run `go run ./M2/yield -leak 0.2`. A fifth of the protons now comes back without making ATP. The 32 falls to 26.4 and the 30 to 24.8, which is less than a fifth. Which ATP does the leak not touch? Then run it with `-ring 9`. With one part more in the ring, one ATP costs 4 protons, and the two counts agree.
:::

## Where the 38 came from

Take the same twelve carriers and the old whole numbers, 3 ATP for NADH and 2 for FADH₂:

$$ 10 \times 3 + 2 \times 2 + 4 = 38. $$

When the electrons of the cytosol enter lower down, it is two less, and that gives 36. The three high steps of the staircase seemed to be three places where ATP is made, and a measured value below 3 was read as 3, since a fraction made no sense [@hinkle2005]. With Mitchell's store of protons fractions became possible, and better measurements stayed below 3. From about 1990 on the books changed their number to 30 to 32 [@call2026].

::: compare cmp:m2-07-three-counts (The same glucose, counted three times)
| | Old books | Round protons | The ring of eight |
| --- | --- | --- | --- |
| ATP for one NADH in the matrix | 3 | 2.5 | 2.7 |
| ATP for one FADH₂ | 2 | 1.5 | 1.6 |
| ATP made without the chain | 4 | 4 | 4 |
| ATP for one glucose, high way in | 38 | 32 | 34.5 |
| ATP for one glucose, low way in | 36 | 30 | 32.4 |
:::

## Why it was never a whole number

What is the last column? In 2010 the group of John Walker looked at ATP synthase from the heart of cattle, and found that eight protons are enough for three ATP [@watt2010]. That is $8/3 \approx 2.67$ protons for one ATP. Add one for the delivery of phosphate and ADP, and you get about 3.67.

::: example ex:m2-07-ring-of-eight (The count with a ring of eight)
Use $11/3 \approx 3.67$ protons for each ATP in place of 4.

*High way in.* $112 \times 3/11 \approx 30.5$, and with the 4 others 34.5.

*Low way in.* $104 \times 3/11 \approx 28.4$, and with the 4 others 32.4.

*Look back.* The count changed by about two ATP, and no cell has changed.
:::

So why do most books stay with 30 to 32? There are three more reasons why a living cell gets less than the count.

*The membrane leaks.* Some protons find their way back without passing the synthase. In resting liver cells of the rat, about a quarter of the oxygen is used to make up for this leak [@call2026]. With the leak counted in, such cells made only about 1.3 ATP for each atom of oxygen [@brand1993].

*Protons pay for other things.* Pyruvate and calcium come into the matrix at the cost of the same store.

*Electrons leave the line.* A cell that grows takes carbon and electrons out for building.

So say "about 30", or say "30 or 32, if 10, 6 and 4 hold and nothing leaks".

How much of the energy is caught? $30 \times 30.5 = 915$ kilojoules per mole of glucose, out of 2,840, is about 32 percent at standard conditions [@nelson2021]. In a cell a mole of ATP is worth 50 kilojoules or more (Chapter 2, ATP pays for work), and then $30 \times 50 = 1500$ is about half.
