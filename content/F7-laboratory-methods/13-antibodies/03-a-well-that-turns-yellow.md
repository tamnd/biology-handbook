---
title: A well that turns yellow
---

A blot takes a long day and gives you ten lanes. What if you have two hundred samples and one question: how much X is in each? Then leave out the gel. Let the protein sit on the bottom of a small well, and let the enzyme on the antibody make a coloured liquid.

Two groups had this idea at the same time and did not know of each other. In Stockholm Eva Engvall and Peter Perlmann published it in 1971 [@engvall1971]. In the Netherlands Bauke van Weemen and Anton Schuurs published it in the same year [@vanweemen1971; @lequin2005]. Until then such small amounts were measured with radioactive labels. An enzyme needs no lead wall, and it does not fade away on the shelf by its own clock.

::: definition def:f7-13-elisa (ELISA) {lean="none: a term of laboratory practice"}
In an **ELISA** a protein is held on the wall of a small well and found with an antibody that carries an enzyme. The enzyme makes a colour, and the colour is measured. The letters stand for enzyme-linked immunosorbent assay.
:::

## A well in section

The best form uses two antibodies against two patches of the same protein. One of them catches, and the other shows. @fig:f7-13-well (a) cuts such a well open.

::: mechanism mech:f7-13-from-protein-to-yellow (From a protein to a yellow well)
1. The first antibody sticks to the plastic. It is the catcher.
2. The bare plastic is covered with a harmless protein, as the sheet was.
3. The sample comes in. X is caught by one patch, and all that is not caught is washed out.
4. The second hand comes, an antibody against *another* patch of X. It carries the enzyme, and what stays loose is washed out.
5. A colourless substance is added, and the enzymes turn it yellow. The more X, the more enzyme and the more yellow.

::: figure fig:f7-13-well {fig=f7-13-well width=1 alt="Above, a well cut open in five steps: antibodies stand on the bottom, grey protein covers the plastic, X is caught, a second antibody with an enzyme sits on X, the liquid is yellow. Below, a curve of the reading against the concentration of X on a scale of powers of ten. It is an S that is steep in the middle and flat at both ends. Two lines lead from the readings 0.21 and 0.63 to 3 and 9."}
(a) One well, cut open. (b) The curve of known samples, as an example with made-up numbers. The bent curve is right, and a ruler would be wrong.
:::
:::

Two patches are better than one. Suppose bottle B is the antibody that carries the enzyme and bottle A is the catcher. B would hold on to the protein of 60 kDa as well. But this protein was never caught, and the water has carried it off. A wrong protein must now deceive two hands at once.

## The curve that is not a line

A machine sends light through the well and gives the [[absorbance]]. To turn it into an amount, you fill some wells with known amounts of X, as in Chapter 1. There the known samples lay on a [[calibration-line]]. Here they do not.

::: example ex:f7-13-read-the-curve (Read the curve)
*Example with made-up numbers.* Six wells with known amounts:

| X, ng/mL | 1 | 3 | 10 | 30 | 100 | 300 |
| --- | --- | --- | --- | --- | --- | --- |
| Reading | 0.06 | 0.21 | 0.69 | 1.48 | 2.20 | 2.47 |

The cool yeast of our running case gave 0.21, 0.18 and 0.24 in three cultures, with a mean of 0.21. The warm yeast gave 0.60, 0.68 and 0.61, with a mean of 0.63. From the curve in @fig:f7-13-well you read $\qty{3}{ng/mL}$ for the cool and $\qty{9}{ng/mL}$ for the warm juice. So X rises by $9/3 = 3.0$. Here the readings have the same ratio, $0.63/0.21 = 3.0$, for both lie in the lower part, where the curve is still nearly straight.

*Now the upper end.* From 100 to 300 the amount grows threefold, and the reading only by $2.47/2.20 = 1.12$. A person who draws a straight line from zero through the third point has a slope of $0.69/10 = 0.069$. They would turn the reading 2.20 into $2.20/0.069 = 31.9$ in place of 100.
:::

Why does it bend? At the top the catchers are all taken. More X finds no place and is washed out. At the bottom a little enzyme sticks to the wall without any X, and the small reading drowns in this rest. So the curve has a floor, a slope and a ceiling. You may read on the slope only.

What do you do with a sample at the ceiling? You thin it, ten times for example, measure again and multiply by ten.

## What is gained and what is lost

The well gives a number for each sample, and it does so for hundreds of them in a day. But there is no ladder in it. Whatever holds the enzyme counts as X.

::: example ex:f7-13-one-colour-for-two (One colour for two proteins)
*Example with made-up numbers.* Let the whole yeast juice stick to the plastic, with no catcher, and use bottle B. In the units of the blot in @ex:f7-13-read-the-sheet the cool well gets 100 from X and 200 from the protein of 60 kDa. The warm well gets 300 and 200. The colour adds them up:
$$ (300 + 200)/(100 + 200) = 1.67 $$
A true threefold rise looks like less than twofold. On the blot the same bottle gave the right answer, because there the two stood at different heights.
:::

This is the answer to the first question of the prediction. A steady wrong signal does not make a rise larger. It hides it.

One more fault sits in the sample. The juice of a cell may contain something that disturbs the enzyme or loosens the hands. The test for this is the spike of Chapter 2: you add a known amount of X to a portion of the sample and look whether all of it is found.

*What is measured?* The yellow of the liquid. *What is assumed?* That the enzyme stands in the well only where X is, and that X in the sample behaves like X in the known wells. *How does it fail?* A wrong protein, a full bottom, a juice that disturbs. *What does a reader ask to see?* The curve with its points, the wells without X, juice of the strain without the gene, and the result of the spike.

::: check chk:f7-13-at-the-ceiling
Two samples give 2.45 and 2.47. A report says: "Both hold the same amount of X." Use the curve of @fig:f7-13-well. What is wrong, and what should be done?
:::

::: check chk:f7-13-two-patches
A cell cuts X in the middle. The catcher holds on to the front half and the other antibody to the back half. What does the well report? What would a blot show, with one of the two antibodies?
:::
