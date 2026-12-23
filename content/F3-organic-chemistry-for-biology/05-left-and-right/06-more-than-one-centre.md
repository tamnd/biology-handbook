---
title: More than one centre
---

So far each molecule has had one stereocentre and two mirror forms. Real molecules often have several. A sugar has a row of them; a steroid has many. With more than one stereocentre the count of forms grows, and a new relationship appears between them. This section counts the forms and names the new relationship.

## Counting the forms

Each stereocentre can be set two ways, R or S, and the settings are independent. So a molecule with two stereocentres has up to $2 \times 2 = 4$ forms, one with three has up to $2^3 = 8$, and in general a molecule with $n$ stereocentres has at most $2^n$ stereoisomers. @fig:f3-05-two-centres lays out the four forms for two stereocentres.

::: figure fig:f3-05-two-centres {fig=f3-05-two-centres width=1 alt="At the top a short chain with two carbons each marked by a red dot, the two stereocentres, with the note two stereocentres, two to the power two is four. Below are four boxes labelled R R, S S, R S and S R. A line joins R R and S S, labelled a pair of enantiomers. A brace under R S and S R labels them one molecule, the meso form. A note reads so three stereoisomers in all."}
The four ways to set two stereocentres: $(R,R)$, $(S,S)$, $(R,S)$ and $(S,R)$. The first two are a pair of enantiomers. For a symmetric molecule the last two are the same molecule, a meso form, so there are three stereoisomers in all.
:::

The word "at most" matters, and the reason is the heart of this section. Among the forms, some pairs are mirror images and some are not. The pair in which every stereocentre is opposite, such as $(R,R)$ and $(S,S)$, are mirror images: they are enantiomers. But $(R,R)$ and $(R,S)$ are not mirror images, because only one of the two centres is flipped. They are different molecules, yet neither is the other's reflection. Such a pair has its own name.

::: definition def:diastereomer (Diastereomer)
Two stereoisomers are **diastereomers** when they are not mirror images of each other. They differ at some stereocentres but not at all of them. Unlike enantiomers, diastereomers are genuinely different compounds: they have different melting points, different boiling points and different behaviour, because no symmetry ties their properties together.
:::

This difference is useful. Because diastereomers have different melting points and solubilities, they can be told apart and separated by ordinary means, unlike enantiomers, which share all of these. Turning a stubborn pair of enantiomers into a pair of diastereomers, by attaching a handed helper to each, is one of the standard ways to pull enantiomers apart.

## The meso form, and a return to Pasteur

Sometimes two of the four forms turn out to be the same molecule. Tartaric acid, the compound Pasteur sorted by hand, is the classic case. It has two stereocentres, so the counting rule allows up to four forms. But the molecule is symmetric: the $(R,S)$ arrangement has a mirror plane running through its middle, so one half is the reflection of the other, and the whole molecule is therefore achiral. It can be laid on its own mirror image, so $(R,S)$ and $(S,R)$ are one and the same. A molecule like this, built from stereocentres yet achiral because of an inner mirror plane, is called a meso form.

So tartaric acid has three stereoisomers, not four: a pair of enantiomers, $(R,R)$ and $(S,S)$, which are handed and bend light in opposite ways, and the single meso form, which is achiral and bends light not at all. When Pasteur picked his crystals into two piles, he was separating the two handed forms; the meso form, had it been present, would have gone with neither. The chapter closes where it opened, with the salt under Pasteur's microscope, now understood down to its last carbon.

## Many medicines are handed

Handedness is not a rare feature of exotic molecules. It is everywhere in the medicines on a shelf. @fig:f3-05-medicines-chiral counts the stereocentres in ten common ones.

::: figure fig:f3-05-medicines-chiral {fig=f3-05-medicines-chiral width=0.95 alt="A horizontal bar chart of the number of stereocentres in ten medicines, counted from the standard structure. Morphine has five, penicillin G three, menthol three, thalidomide one, adrenaline one, naproxen one, ibuprofen one, and caffeine, aspirin and paracetamol zero each. The bars run from a baseline marked zero to five stereocentres."}
The number of stereocentres in ten common medicines, counted from the standard structure of each. Zero means the drug is achiral and has one form; morphine, with five, could in principle have up to $2^5 = 32$. Many everyday drugs are handed, which is why each hand must be checked.
:::

A drug with five stereocentres, such as morphine, could in principle take an enormous number of forms, though the way it is made gives one. The lesson of @sec:why-life-tells-left-from-right returns with force: for every one of these handed drugs, the body may treat the two hands differently, so the maker must know what each hand does. You can count the stereocentres of any drug yourself from its structure, by eye for a small one and by computer for a large one. The data lab below does it for twenty.

::: lab lab:f3-05-count-chiral (Count the stereocentres in twenty medicines) {kind=home hazard=0 minutes=60 replicates=1 people=self control="achiral drugs that should return zero"}
*Question.* How many stereocentres does each of twenty common medicines have, and how many of the twenty are chiral?

*Your prediction.* Before you run anything, guess what fraction of common medicines are chiral: a few, about half, or most.

*You need.* A computer with the free chemistry toolkit RDKit, and the names or structures of twenty medicines. No laboratory and no chemicals: this lab is done entirely on the structures, so it carries no chemical hazard.

::: safety
This lab runs on a computer and uses no chemicals and no medicines: you handle structures, not substances. Do not buy, open or taste any medicine for this lab. Take a short break from the screen every twenty minutes to rest your eyes. There is no chemical step here: do not add any household cleaning product, and never mix cleaning products together, in this or any home lab.
:::

*Steps.*

1. For each medicine, get its structure as a SMILES string, the short text code for a molecule, from a public database.
2. Read each structure into RDKit and ask it to find the stereocentres, both the ones already assigned and the possible ones.
3. Record the count for each drug in a table, from zero upward.
4. As a control, include a few drugs you know to be achiral, such as aspirin and paracetamol. They must return zero. If they do not, your structures are wrong.
5. Count how many of the twenty have one or more stereocentres, and compare with your prediction.

*What you should see.* Most of the twenty are chiral, many with more than one stereocentre, matching the pattern of @fig:f3-05-medicines-chiral. The achiral controls return zero. Handedness is the rule among medicines, not the exception.

*What could be wrong.* A SMILES string may carry handedness already, or none; be sure you are counting stereocentres, not reading off a single named form. A drawing error gives a wrong count, which is why the achiral controls matter. Some atoms other than carbon can be stereocentres, and a careful tool counts those too.
:::

With this the chapter is complete: you can find a handed carbon, name its two forms, say why the cell reads one of them, and count the forms when there are several.

::: check chk:f3-05-two-power-n
A molecule has three stereocentres and no special symmetry. What is the largest number of stereoisomers it can have, and how many enantiomeric pairs is that?
:::

::: check chk:f3-05-meso
Tartaric acid has two stereocentres but only three stereoisomers, not four. Explain what a meso form is, and why it bends a beam of light by zero degrees even though it has stereocentres.
:::
