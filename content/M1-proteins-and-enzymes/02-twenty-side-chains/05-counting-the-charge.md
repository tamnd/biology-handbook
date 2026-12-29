---
title: Counting the charge
---

Take four beads and make a small peptide on paper: alanine, aspartate, histidine, lysine. In one-letter code it is ADHK. A dry powder of it has no pH. The moment you dissolve it, the water decides what charge it has. You can find that charge by counting on your fingers, and then with one formula.

## Five groups, four waters

Which groups of ADHK can trade a proton? There is the amino end on the alanine, the side chains of aspartate, histidine and lysine, and the carboxyl end on the lysine. That makes three base groups and two acid groups.

::: definition def:m1-02-net-charge (Net charge) {lean="none: a sum of signed charges, used here as a term of chemistry"}
The **net charge** of a molecule is the number of its positive charges minus the number of its negative charges. For many copies in a solution it is a mean, so it need not be a whole number.
:::

Now put the peptide into four waters, as in @fig:m1-02-peptide-strip. Remember the rule: a group whose pKa lies above the pH holds its proton. A group whose pKa lies below the pH has lost it.

::: mechanism mech:m1-02-charge-falls (How the net charge of a peptide falls when the pH rises)
1. At pH 2 the water is full of protons, and each group holds one. The three base groups are positive. The two acid groups are neutral. The net charge is $+3$.
2. At pH 5 the pH has passed 3.7. The side chain of aspartate and the carboxyl end have lost their protons and are negative. The three base groups are still positive. The net charge is $+1$.
3. At pH 9.2 it has also passed 6.5 and 8.0. Histidine and the amino end have lost their protons and are neutral. Lysine is still positive. With two negative charges the net charge is $-1$.
4. At pH 12 it has passed 10.4 as well. Lysine is neutral. Two negative charges are left, and the net charge is $-2$.

::: figure fig:m1-02-peptide-strip {fig=m1-02-peptide-strip width=1 alt="Four panels, each with the same chain of four beads A, D, H and K from left to right, with an amino end and a carboxyl end. Panel a, pH 2: plus signs at the amino end, on H and on K, no minus sign, net plus 3. Panel b, pH 5: plus signs at the amino end, on H and K, minus signs on D and at the carboxyl end, net plus 1. Panel c, pH 9.2: a plus sign on K only, minus signs on D and at the carboxyl end, net minus 1. Panel d, pH 12: minus signs on D and at the carboxyl end, net minus 2."}
The peptide ADHK in four waters. Each panel shows the most common state. An empty circle marks a group that could carry a charge and is neutral at this pH. The peptide is an example, and the drawing is not to scale.
:::
:::

Look at the direction. In each step a proton leaves, and each proton takes one positive charge away. The net charge can only fall when the pH rises. Turn it round, and you have the answer to your first prediction: when you add acid, the net charge goes up. At pH 2 the negative group has become neutral, and the positive ones stay.

## Whole numbers first, then the exact sum

Counting with whole numbers is quick and good as long as the pH is at least one unit away from each pKa. Near a pKa, a group is half here and half there. Then you add up fractions.

In words: each base group gives $+1$ times the fraction that holds the proton. Each acid group gives $-1$ times the fraction that has lost it. Add all of them.

$$ q = \sum_\mathrm{base} \frac{1}{1 + 10^{\mathrm{pH} - \mathrm{p}K_\mathrm{a}}} - \sum_\mathrm{acid} \frac{1}{1 + 10^{\mathrm{p}K_\mathrm{a} - \mathrm{pH}}} $$

Here $q$ is the net charge, counted in units of the charge of one proton.

::: example ex:m1-02-adhk-at-blood-ph (The charge of ADHK at pH 7.4)
| Group | pKa | Fraction with a charge at pH 7.4 | Charge |
| --- | --- | --- | --- |
| amino end | 8.0 | 0.80 | $+0.80$ |
| histidine | 6.5 | 0.11 | $+0.11$ |
| lysine | 10.4 | 1.00 | $+1.00$ |
| aspartate | 3.7 | 1.00 | $-1.00$ |
| carboxyl end | 3.7 | 1.00 | $-1.00$ |

The sum is
$$ 0.80 + 0.11 + 1.00 - 1.00 - 1.00 = -0.09. $$
In blood, this peptide would have nearly no net charge. The whole-number rule would say: amino end $+1$, lysine $+1$, histidine 0, aspartate and carboxyl end $-1$ each, so 0. That is close. At pH 6.5, in the middle of the histidine step, the exact sum is $+0.47$, and no whole number is right.
:::

The charge of a proton cannot be cut, so $-0.09$ is a mean over many copies. At one moment most peptides have the charge 0, some have $-1$ and some $+1$.

## A real protein: the egg lysozyme

Go back to @fig:m1-02-lysozyme-chain and count signs. Lysozyme has 6 lysines, 11 arginines and 1 histidine, and it has 7 aspartates and 2 glutamates. Its three tyrosines are neutral up to pH 9. Its eight cysteines are tied in pairs and have no proton to lose. Add the two ends.

::: example ex:m1-02-lysozyme-charge (The net charge of lysozyme at pH 7)
Use whole numbers. At pH 7 the lysines, the arginines and the amino end are positive, and histidine is mostly neutral:
$$ 6 + 11 + 1 = 18. $$
The aspartates, the glutamates and the carboxyl end are negative:
$$ 7 + 2 + 1 = 10. $$
The net charge is
$$ 18 - 10 = 8. $$
The formula with fractions gives $+8.2$ with the pKa set of this chapter.
:::

So in the white of an egg a lysozyme molecule goes about with eight positive charges to spare. This is of use to a chick, for the wall of a bacterium is negative, and the two attract each other.

Be honest about the number. The formula assumes that each group has the pKa of a short peptide and does not feel the others. In a folded protein both assumptions are wrong in detail. For the net charge the errors often cancel, since some values shift up and others down. For a single group they do not. A calculated net charge is good for a plan and does not replace a measurement.

::: pitfall
The amino group and the carboxyl group inside the chain do not count, since they are parts of peptide bonds. A chain of 129 residues has one amino end and one carboxyl end, not 129 of each.
:::

::: check chk:m1-02-which-groups
Which groups of the peptide Gly-Lys-Asp-Glu-Gly can trade a proton? What is the net charge at pH 7 in whole numbers?
:::
