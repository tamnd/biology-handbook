---
title: Two electrons and a hydride
---

Your muscles make lactate when you run fast, and the liver turns it back. The first step on the way back takes two hydrogens off the middle carbon of lactate. That carbon has an OH group and one hydrogen before the step, and a double bond to oxygen after it. By the count of the last section it could give 4 electrons before, and now it can give 2.

Two electrons are gone. No oxygen was there. Look at what else is in the equation:

$$ \text{lactate} + \mathrm{NAD^+} \rightleftharpoons \text{pyruvate} + \mathrm{NADH} + \mathrm{H^+} $$ {#eq:m2-03-lactate}

$\mathrm{NAD^+}$ took them. You met it in F3 and in M1: [[nad|nicotinamide adenine dinucleotide]], a small molecule that goes from enzyme to enzyme.

::: definition def:m2-03-electron-carrier (Electron carrier) {lean="none: a term of biochemistry, not a statement of mathematics"}
An **electron carrier** is a molecule that takes electrons in one reaction and gives them away in another, and is then as it was before. The form that holds the electrons is called reduced, and the form without them is called oxidised.
:::

A word on names, for this chapter and for the whole volume. NAD stands for the pair or for its empty form, $\mathrm{NAD^+}$. NADH is always the full form, with two electrons more. The plus sign tells of a charge on the ring. The whole molecule has two phosphates with negative charges, so $\mathrm{NAD^+}$ as a whole is not a positive ion.

## One carbon changes

NAD is a large molecule: its full form has a molar mass of 665 grams per mole. It is built from two nucleotides, the units that also build RNA, joined at their phosphates. One of the two has adenine as its base, and the other has a ring named nicotinamide. Only the nicotinamide ring does the work, and in this ring one carbon (@fig:m2-03-nad-ring). It is carbon 4, straight across from the nitrogen.

::: figure fig:m2-03-nad-ring {fig=m2-03-nad-ring width=1 alt="Two rings of six atoms with a nitrogen at the bottom, joined by a pair of arrows. Left, the empty form: the ring has three double bonds, a plus sign on the nitrogen, and one hydrogen on carbon 4 at the top. Right, the full form: carbon 4, marked, has two hydrogens, one of them red; the ring has two double bonds and the plus sign is gone. The red hydrogen comes from a lactate molecule on the arrow."}
The ring of NAD, empty and full. Carbon 4 is marked. The red hydrogen came from lactate with both electrons of its bond: a hydride. R is the rest of the molecule.
:::

A hydrogen atom has one electron. The hydrogen that moves here takes both electrons of its bond along, so it is a hydride, $\mathrm{H^-}$. F3 follows the arrows of this [[hydride-transfer|hydride transfer]]. For the count one line is enough: a hydride is one proton and two electrons. It sits down on carbon 4, and the two electrons repair the positive nitrogen.

The second hydrogen of lactate, the one on the OH group, leaves as a proton. It goes into the water. That is the $\mathrm{H^+}$ at the end of @eq:m2-03-lactate, and it is the reason why pH will matter in the next section.

::: check chk:m2-03-where-from
In @fig:m2-03-nad-ring, how many electrons did the ring gain, and how many protons? Why does the plus sign on the nitrogen disappear?
:::

## The other carrier stays at home

Now take a different piece of food. Succinate, a small acid with four carbons, has two $\mathrm{CH_2}$ groups side by side. A cell takes one hydrogen from each, and a double bond between the two carbons is left. But this time $\mathrm{NAD^+}$ does not take them. A [[flavin]] does: flavin adenine dinucleotide, FAD. It becomes $\mathrm{FADH_2}$.

There is a rule of thumb behind these two examples. When the hydrogens come from a carbon and its oxygen, as in lactate or in ethanol, the taker is most often $\mathrm{NAD^+}$. When they come from two neighbouring carbons, as in succinate or in a fatty acid, the taker is most often FAD. The rule has exceptions, and the next two sections give the reason for it.

| | NAD | FAD |
| --- | --- | --- |
| takes | a hydride; a proton goes to the water | two hydrogens, that is two electrons and two protons |
| gives its electrons | two at a time | two at a time or one by one |
| full form | $\mathrm{NADH + H^+}$ | $\mathrm{FADH_2}$ |
| place | goes from enzyme to enzyme | stays in its enzyme |

The last row matters most. NAD is a [[coenzyme]] that comes and goes. FAD is a [[prosthetic-group|prosthetic group]]: it is held so firmly that it does not leave between two rounds, and in some enzymes a bond fixes it for good. So $\mathrm{FADH_2}$ does not drift through the cell with its electrons. The next carrier must come to the enzyme and fetch them.

The second row has its use too. Many carriers further on hold an iron ion, and iron takes one electron at a time. A flavin can take two from the food and give them out singly, as F3 showed.

::: check chk:m2-03-which-carrier
Which carrier do you expect for each step?

1. Ethanol to acetaldehyde.
2. A chain with $-\mathrm{CH_2{-}CH_2}-$ to a chain with $-\mathrm{CH{=}CH}-$.
3. Malate, which has a carbon with one H and one OH, to oxaloacetate, which has a double bond to oxygen there.
:::

## How do we know that the carrier goes round?

M1 told how heavy hydrogen, put on ethanol, was found again on NADH and then on lactate [@fisher1953; @simoni2004]. So the hydrogen goes over in one piece. That the carrier must come back, you can work out for yourself.

::: estimate est:m2-03-nadh-per-day (How much NAD would you need, if it worked once?)
*Oxygen.* The resting person of @est:m2-03-candle-person takes 7.5 millimoles in a minute. A day has 1,440 minutes, so this is 10.8 moles in a day.

*Electrons.* Each oxygen molecule takes 4, so 43 moles of electrons, or 21.6 moles of pairs.

*Carriers.* Suppose each pair rides on NAD once. (Some ride on FAD, so this is a little high.) With 665 grams per mole, 21.6 moles have a mass of 14 kilograms.

Nobody holds 14 kilograms of it, and nobody eats it either. The body has a small stock, and each molecule works many times a day.
:::

An empty carrier is not used up. It is ready. But if nothing takes the electrons off NADH, then soon every carrier is full, and the reactions that need an empty one stop. Chapter 5, When oxygen is short, returns to this. In you, most full carriers are emptied into oxygen, by the carriers of Chapter 7, The respiratory chain.

What makes the electrons go that way, from food to NAD and from NAD to oxygen, and not back? For that you need a scale.
