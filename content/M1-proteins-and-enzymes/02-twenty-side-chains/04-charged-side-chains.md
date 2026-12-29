---
title: Charged side chains
---

A Japanese soup often begins with a dried brown seaweed, kombu. The chemist Kikunae Ikeda wanted to know what gave the broth its full, savoury taste. In 1908 he worked up \qty{12}{kg} of dried kombu and got \qty{30}{g} of crystals from it. They were a salt of glutamic acid [@kurihara2015]. The same amino acid matters for the savoury taste of fish sauce, *nước mắm* [@wangyulu2019]. If you know it, you know the taste of a side chain. At the pH of a soup it has given its proton away, and it carries a minus sign.

## Five side chains that trade protons

Two side chains end in a carboxyl group. *Aspartate* has one $\mathrm{CH_2}$ before it, and *glutamate* has two. In a cell both are negative.

*Lysine* has a long arm of four $\mathrm{CH_2}$ groups with an amino group at the tip. In a cell it holds an extra proton and is positive. *Arginine* has a flat group with three nitrogen atoms at the end of its arm. It is positive, and the charge is spread over the whole group.

*Histidine* has a flat ring of five atoms, two of them nitrogen. It can be positive, or it can be neutral. In a cell it is often in between, some copies with the proton and some without.

Two more can lose a proton. The thiol of *cysteine* and the $\mathrm{OH}$ of *tyrosine* are weak acids. Near pH 7 most of them hold their proton and are neutral. In soapy water they lose it and become negative.

Do not mix up the two kinds. An acid group is neutral with its proton and negative without it. A base group is positive with its proton and neutral without it. In both cases a proton that leaves takes one positive charge away.

## The number that decides

Recall two things from Volume F2. The [[pka|pKa]] of a group is the pH at which half of its copies hold their proton. The [[henderson-hasselbalch-equation]] says how the balance shifts on both sides of it: each step of one pH unit changes the ratio of the two forms by a factor of ten.

Turn this into a fraction, in words first. At a pH one unit above the pKa there are ten copies without the proton for each copy with it. So 1 of 11 holds the proton. Two units above, it is 1 of 101. In general the fraction that holds the proton is
$$ f = \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}}. $$
The fraction without the proton is $1 - f$.

::: example ex:m1-02-histidine-at-body-ph (Lysine, histidine and glutamate in blood)
Take pKa values of 10.4 for lysine, 6.5 for histidine and 4.3 for glutamate, and the pH 7.4 of blood.

For lysine, $10^{7.4 - 10.4} = 10^{-3} = 0.001$, and
$$ f = \frac{1}{1 + 0.001} = 0.999. $$
So 999 of 1,000 lysines are positive.

For histidine, $10^{7.4 - 6.5} = 10^{0.9} = 7.94$, and
$$ f = \frac{1}{1 + 7.94} = 0.11. $$
About 11 of 100 are positive at any moment.

For glutamate, $10^{7.4 - 4.3} = 10^{3.1} = 1259$. Only 1 of 1,260 holds its proton. The others are negative.
:::

Protons hop on and off all the time. So each single histidine is positive for about 11 percent of the time.

## Not the values of the bottle

Where do the pKa values come from? Volume F3 gave you values for free amino acids, such as 2.3 for the carboxyl group on the alpha carbon and 9.6 for the amino group. In a chain these two groups are gone, except at the ends, and there the old partner is no longer close by. So a free amino acid is the wrong model for a residue.

::: evidence ev:m1-02-pentapeptides (What is the pKa of a side chain in a chain?)
*Question.* Which pKa does each side chain have when it sits in a chain, with nothing special around it?

*Method.* Richard Thurlkill and co-workers had short peptides made: two alanines, the residue to be tested, two alanines more. Both ends were closed with caps that carry no charge. So each peptide had one group that could trade a proton. For the two ends of a chain they used peptides without caps. They added acid or base in small known amounts and measured the pH after each step, at \qty{25}{°C} in \qty{0.1}{mol/L} potassium chloride [@thurlkill2006].

*Control.* The solution without peptide went through the same steps. What water and salt took up was subtracted.

*Result.* The half points of the acid groups lay at pH 3.67 (carboxyl end), 3.67 (aspartate), 4.25 (glutamate), 8.55 (cysteine) and 9.84 (tyrosine). Those of the base groups lay at 6.54 (histidine), 8.00 (amino end) and 10.40 (lysine).

*Rules out.* That the values of free amino acids can be used for a chain without a second look. The carboxyl group moved from about 2.3 to 3.67, and the amino group from about 9.6 to 8.00, because the charge of the other sign now sits at the far end.

*Open.* Arginine is missing. Its pKa is so high that this method cannot see it well.
:::

For arginine, most books print a value near 12 or 12.5. It goes back to the 1920s and 1930s. In 2015 Carolyn Fitch and co-workers measured it with two independent methods and found 13.8 [@fitch2015]. At each pH that a cell can stand, arginine is positive.

For this chapter we round the numbers and use one set. The acid groups have 3.7 (carboxyl end), 3.7 (aspartate), 4.3 (glutamate), 8.6 (cysteine) and 9.8 (tyrosine). The base groups have 6.5 (histidine), 8.0 (amino end), 10.4 (lysine) and 13.8 (arginine).

## What a neighbour can do

These are the values for a side chain with water all around it. In a folded protein it has neighbours. Nick Pace and co-workers collected 541 measured values from 78 folded proteins [@pace2009b]. The mean of each kind lies near the peptide value, but the single values are spread widely.

| Group | Short peptide | Mean in proteins | Lowest and highest |
| --- | --- | --- | --- |
| aspartate | 3.7 | 3.5 | 0.5 and 9.2 |
| glutamate | 4.3 | 4.2 | 2.1 and 8.8 |
| carboxyl end | 3.7 | 3.3 | 2.4 and 5.9 |
| histidine | 6.5 | 6.6 | 2.4 and 9.2 |
| amino end | 8.0 | 7.7 | 6.8 and 9.1 |
| cysteine | 8.6 | 6.8 | 2.5 and 11.1 |
| tyrosine | 9.8 | 10.3 | 6.1 and 12.1 |
| lysine | 10.4 | 10.5 | 5.7 and 12.1 |

Two rules explain most of the shifts.

*Neighbours with charge.* A positive neighbour makes it easier for an acid group to be negative. The pKa of the acid group falls. A negative neighbour makes it harder, and the pKa rises.

*An oily place.* Oil is a bad home for any charge. A lysine in oil would sooner lose its proton and be neutral, so its pKa falls. An aspartate in oil would sooner keep its proton, so its pKa rises.

The second rule was put to a hard test. Daniel Isom and co-workers took a small enzyme from a bacterium and made 25 versions of it. In each version one residue in the inside was replaced by lysine. Six of these lysines kept their usual pKa of about 10.4. In the other 19 it was lower, and in one it had fallen to 5.3 [@isom2011]. At pH 7.4 that lysine is neutral in
$$ 1 - \frac{1}{1 + 10^{7.4 - 5.3}} = 0.992 $$
of its copies. So the sentence "lysine is positive" is a sentence about lysine in water.

Enzymes use such places. A residue with a shifted pKa can give or take a proton at a pH where its brothers could not. Chapter 12, Inside the active site, shows some of them at work.

::: check chk:m1-02-count-protons
At pH 5.3 a histidine has pKa 6.3. What fraction of its copies is positive? Do it without a calculator.
:::

::: check chk:m1-02-shift-direction
An aspartate sits beside two lysines on the surface of a protein. Will its pKa be higher or lower than 3.7? And that of an aspartate between leucines in the inside?
:::

::: check chk:m1-02-cysteine-at-7
What fraction of cysteines with pKa 8.6 is negative at pH 7.4? Is it right to call cysteine "neutral" in a cell?
:::
