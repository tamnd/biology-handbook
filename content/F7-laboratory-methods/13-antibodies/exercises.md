---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:f7-13-which-use {level=1 kind=context}
Choose a blot, a well or a stain for each question, and give one reason.

1. In which cells of a leaf is a protein made?
2. How much X do 150 samples of yeast hold?
3. Has the protein been cut to a shorter form?
4. Does the protein go into the nucleus when the cell is warmed?
:::

::: exercise exr:f7-13-grip-and-crowd {level=2 kind=computation}
*Made-up numbers.* An antibody holds X with a dissociation constant of $\qty{2}{nM}$ and Z with $\qty{200}{nM}$. A cell holds 500 molecules of X and 20,000 of Z. Assume that the antibody is in large excess.

1. Which share of X and which share of Z is occupied at $\qty{20}{nM}$ antibody? How many antibodies sit on each?
2. Do the same for $\qty{2}{nM}$.
3. At which of the two concentrations is the picture better? What is the price?
:::

::: exercise exr:f7-13-how-many-in-a-cell {level=2 kind=estimation}
In 1979 Towbin and co-workers could see $\qty{100}{pg}$ of a protein on their sheet [@towbin1979]. Suppose that your blot does the same. A lane holds the juice of about 10 million cells. The protein weighs 50 kDa.

1. How many molecules are 100 pg?
2. How many molecules must one cell hold so that the band can be seen?
3. A yeast cell holds some tens of millions of protein molecules. Roughly which share may this protein be at the least?
:::

::: exercise exr:f7-13-read-a-cut-figure {level=1 kind=context}
A paper shows two narrow strips. The upper one is marked "X" and the lower one "Pgk1". There is no ladder, and the text says "a representative blot".

1. Name three things that you cannot see.
2. Write one polite sentence to the authors in which you ask for the most important one.
:::

::: exercise exr:f7-13-plate-of-yeast {level=2 kind=data}
*Made-up numbers.* Use the table of @ex:f7-13-read-the-curve. Between two points assume a straight line.

1. A sample gives 0.45. How much X does it hold?
2. A second sample was thinned ten times and gives 1.00. How much X did it hold before?
3. A third gives 0.03. What do you write into the table?
4. A fourth gives 2.46. What do you do?
:::

::: exercise exr:f7-13-spike-in-the-well {level=2 kind=computation}
*Made-up numbers.* A plant juice gives $\qty{4.0}{ng/mL}$ of a protein. To another portion $\qty{10.0}{ng/mL}$ were added, and it gives $\qty{9.0}{ng/mL}$.

1. Which part of the added amount came back?
2. What is the corrected amount in the juice, if the protein of the juice is lost in the same way?
3. The juice is thinned five times, and now the whole of an added amount comes back. What was the likely cause?
:::

::: exercise exr:f7-13-hidden-rise {level=2 kind=derivation}
In a well X gives the signal $x$, and a wrong protein always adds $w$. After the treatment X is $r$ times as large, with $r > 1$.

1. Show that the well reports the factor $(r x + w)/(x + w)$.
2. Show that it is always smaller than $r$ when $w > 0$.
3. The well reports 1.5, and the blot shows that $r = 3$. How large is $w$ compared with $x$?
:::

::: exercise exr:f7-13-brown-count {level=1 kind=data}
*Made-up numbers.* In slices of worms you count cells with a stain.

| Slice | cells | stained |
| --- | --- | --- |
| normal, both antibodies | 250 | 90 |
| normal, second antibody only | 200 | 4 |
| without the gene, both antibodies | 240 | 12 |

1. Calculate the three shares.
2. Which share of the stained cells in the first row can be due to the protein?
3. Compare with the table in @ex:f7-13-three-slices. Which antibody would you use, and why?
:::

::: exercise exr:f7-13-label-and-truth {level=2 kind=data}
In the study of @ev:f7-13-bottles-on-trial companies had recommended 578 of the bottles for blots. Of these 44 percent passed, 35 percent showed the right band and others as well, and 21 percent failed.

1. How many bottles are these?
2. For which of the three groups can a blot still be used with care? For which use would you not take this group?
3. Of 143 bottles recommended for pulling out, 58 percent worked, and of 471 that were not recommended, 37 percent did. Say in one sentence what the recommendation is worth.
:::

::: exercise exr:f7-13-value-by-hand {level=1 kind=computation}
*Made-up numbers.* A test for antibodies passes 80 percent of the good and 5 percent of the bad ones.

1. Of 500 bottles, 100 are good. How many good and how many bad ones pass? What is a "yes" worth?
2. What is it worth if 250 of the 500 are good?
3. Bring the first answer in line with the formula of @prop:f7-13-value-of-a-positive.
:::

::: exercise exr:f7-13-when-is-yes-half {level=2 kind=derivation}
Use the formula of @prop:f7-13-value-of-a-positive.

1. For which $q$ is a "yes" worth exactly one half? Express $q$ by $s$ and $f$.
2. Calculate it for $s = 0.9$ and $f = 0.2$, and for $f = 0.01$.
3. What does the formula give when $s = f$? What does this say about the test?
:::

::: exercise exr:f7-13-repeat-with-chance {level=3 kind=derivation}
A bad bottle can pass for two reasons. For a part $a$ of the bad ones there is a lasting reason, a wrong protein of the right size: they pass each time. The others pass by chance, with the share $b$, anew each time. The good ones pass each time.

1. Show that after one test the share of bad ones that pass is $a + (1 - a) b$, and after $k$ tests $a + (1 - a) b^k$.
2. Take $a = 0.1$, $b = 0.2$ and 1,000 bottles, of which 400 are good. What is a "yes" worth after 1, 2 and 5 tests?
3. Towards which value does it go when you repeat for ever? What would lift it further?
:::

::: exercise exr:f7-13-plan-with-little-money {level=3 kind=context}
You study a protein of a plant and find four antibodies for sale. You have money for two of them and for one other experiment. You want to know in which cells of the root the protein is.

1. What do you look for before you buy? Name three places or kinds of proof.
2. Plan the slices, with all controls. Say for each control which doubt it removes.
3. Suppose no plant without the gene exists. What takes its place, and what stays open?
:::

::: exercise exr:f7-13-real-figure {level=3 kind=data}
Look for a paper on yeast, on worms or on a plant that you can read for free and that shows a blot. Choose one panel.

1. Write down what was measured and which bands you see.
2. List the controls that are there. For each, name the doubt that it removes.
3. Name the most important control that is missing. Look in the additional files too.
4. Would the main claim fall if the antibody were wrong? Or is there a second way in the paper?
:::
