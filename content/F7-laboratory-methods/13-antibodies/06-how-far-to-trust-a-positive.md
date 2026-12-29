---
title: How far to trust a positive
---

"The test is right nine times in ten" sounds like "I am right with a chance of nine in ten". These are two sentences, and only the first one is about the test.

You met this in Chapter 10 of Volume F4. There, many wrong ideas and few right ones went through one test, and the false alarms made up a large share of the finds (@ex:f4-10-false-share). What is new here is what follows for a laboratory: which second experiment is worth its price?

## A library of a thousand bottles

::: example ex:f7-13-library (A thousand bottles, one test)
*Example with made-up numbers.* A collection holds 1,000 antibodies, and 400 of them find their protein and only this one. You test each on a blot and ask only: is there one band at the right height? Of the good ones 90 percent pass. Of the bad ones 20 percent pass too, for a wrong protein can happen to have the right size.
$$ 400 \times 0.9 = 360, \quad 600 \times 0.2 = 120 $$
So 480 bottles pass, and $360/480 = 0.75$ of them are good. One bottle in four with a "yes" is bad, although the test looked decent. @fig:f7-13-value (a) shows the count.

*And if only 100 of the 1,000 were good?* Then 90 good and 180 bad ones pass, and $90/270 = 0.33$. The test is the same. The meaning of its "yes" is not.
:::

::: proposition prop:f7-13-value-of-a-positive (The value of a positive)
A method says yes for a share $s$ of the true cases and for a share $f$ of the false ones. Both are above 0, and they are the same for every case. Let $q$ be the share of true cases before the test, with $0 < q < 1$. Among the cases where the method says yes, the share that is true is
$$ \frac{s q}{s q + f (1 - q)} $$
This value rises with $q$.
:::

::: proof
Take $N$ cases. Then $q N$ are true, and $(1 - q) N$ are false.

The method says yes for $s q N$ of the true and for $f (1 - q) N$ of the false cases. So it says yes $s q N + f (1 - q) N$ times in all. The true share of this is $s q N$ divided by the sum. The factor $N$ stands above and below and drops out, which gives the formula.

For the second part, divide above and below by $s q$, which is not 0. The value becomes
$$ \frac{1}{1 + \frac{f}{s} \cdot \frac{1 - q}{q}} $$
Now $\frac{1 - q}{q}$ is the same as $\frac{1}{q} - 1$. When $q$ grows, $\frac{1}{q}$ falls, and so does $\frac{1}{q} - 1$. It is multiplied by $\frac{f}{s}$, which is above 0, so the product falls too. The part below the line becomes smaller, and one divided by a smaller positive number is larger. So the value rises with $q$.
:::

The computer program Lean can check the mathematics of such a proof, and not the tube. Whether an antibody binds its target is not a question for Lean.

::: figure fig:f7-13-value {fig=f7-13-value width=1 alt="Left, 100 small squares, each for ten bottles: 40 squares of good and 60 of bad antibodies; 36 good and 12 bad squares pass the test. Right, a curve of the value of a yes against the share of good antibodies before the test. It rises from 0 to 1 and passes 0.33 at 0.1 and 0.75 at 0.4. An arrow leads from 0.75 on the lower axis up to 0.96 on a second curve for an independent test."}
(a) The library after one test, in squares of ten bottles. (b) What a yes is worth hangs on what you had before. The second test starts where the first one ended.
:::

## Once more, or in another way?

A bottle has passed. You are still not sure, and you have one day. You can run the same blot again. Or you can ask a test of another kind.

Think of a bad bottle that passed. Why did it pass? Because it holds on to a wrong protein that happens to have the size of X. Tomorrow this protein will have the same size. The bottle will pass again, and so will each of the other 119. The value is still 0.75. You have paid a day and learned that your hands are steady.

::: example ex:f7-13-second-way (A second way)
*Example with made-up numbers.* Take the 480 bottles that passed the blot. For these, $q$ is now 0.75. The second test asks whether the signal falls when the cells make less messenger RNA for X. Of the good ones 80 percent pass, and of the bad ones 10 percent, for the wrong protein does not know about the gene of X.
$$ 360 \times 0.8 = 288, \quad 120 \times 0.1 = 12, \quad 288/300 = 0.96 $$
The formula gives the same when you put in 0.75 for $q$, 0.8 for $s$ and 0.1 for $f$. Out of one bad bottle in four has become one in twenty five.
:::

This is the answer to the second question of the prediction. The point is not that the second test is better. On good bottles it is even worse. The point is that it *fails for another reason*.

Is a repeat then useless? No. It helps against faults of chance: a drop that missed the well, a bubble in the sheet, an uneven lane. Such a fault does not come twice at the same place. A repeat removes chance, and a second way removes a reason. Before you choose, ask which of the two you fear.

## Five ways to ask

In 2016 a group around Mathias Uhlén wrote down five ways to test an antibody [@uhlen2016]. They stand on different legs.

1. Take away or lower the gene, and see whether the signal falls.
2. Compare many samples with a measurement that uses no antibody, for example of messenger RNA or by weighing. Do the two go up and down together?
3. Use a second antibody that holds on to another patch. Do the two agree?
4. Give cells the gene, or a version that carries a sign of its own.
5. Pull out what the antibody holds, and weigh it. Chapter 14, Weighing molecules, shows how that gives a name.

None is perfect. Two antibodies can share one wrong target, and messenger RNA and protein do not always go together. But they are unlikely to be wrong together.

*What is measured?* The share of right answers among the "yes" answers. *What is assumed?* That $s$ and $f$ are the same for every case, and that the second test does not repeat the faults of the first. *What does a reader ask to see?* Two kinds of evidence, and not the same kind twice.

## One protein in an atlas

The Human Protein Atlas has stained slices of human tissue with many thousands of antibodies and put the pictures on the net [@hpa2026]. For insulin there are four antibodies. It is made in the islands of the pancreas, so we know where the brown should be. @fig:f7-13-tissue has shown you what such a slice looks like. This book prints the notes of the atlas. You find its pictures at `https://www.proteinatlas.org/ENSG00000254647-INS/tissue/pancreas`.

::: lab lab:f7-13-one-protein-in-an-atlas (One protein in an atlas) {kind=data data=insulin-antibodies minutes=45 alt="A table with four antibodies against insulin in rows and with columns for the animal, the target, the stain in island cells, the stain in other gland cells, and the note on the blot."}
You need paper and the table below, with notes from the Human Protein Atlas, version 26.0 [@hpa2026]. No sample and no apparatus are needed. With a connection to the net you can look at the slices too.

| Antibody | Made in | Made against | Island cells | Other gland cells | Blot |
| --- | --- | --- | --- | --- | --- |
| HPA004932 | rabbit | a piece of 77 residues | high | not detected | band of the right size, and more bands |
| CAB000048 | mouse | not known | high | not detected | one band, larger than expected |
| CAB012098 | rabbit | a short piece, made by chemists | high | not detected | one band, larger than expected |
| CAB053843 | mouse | protein from cells with the gene | high | not detected | no band |

For the first one the blot was made with cells that had been given the gene. In the pancreas the atlas counts 12,197 units of messenger RNA for insulin, and in the liver 1.9.

*Question.* Which of the four would you trust in a slice of pancreas, and which on a blot?

*Your prediction.* An antibody that shows no band on a blot is a bad antibody. Write down: true or false.

1. Read the two columns for the slice. In how many of the four does the brown stand in the island cells only?
2. Which of the five ways of this section is it when four antibodies against different pieces agree?
3. Divide the messenger RNA of the pancreas by that of the liver. Which of the five ways uses this number? What would you expect to see in a slice of liver?
4. Now read the column for the blot. Which antibody would you take for a blot, and which doubt remains?
5. Look at CAB053843 again. How can it be good in a slice and blind on a blot? Use the word "patch".
6. *A control.* None of the notes speaks of tissue without the gene. Which of your answers would become safer if there were such a slice? Which would stay as it is?

The table is also in the file `antibodies.csv` of the data set.
:::

::: check chk:f7-13-lab-verdict
Write one sentence about CAB053843 that a colleague could use when they choose an antibody. It must name the use.
:::

::: check chk:f7-13-three-repeats
A paper says: "The result was confirmed in three independent experiments", and all three are blots with the same bottle. Which kind of fault do the three remove, and which one not?
:::
