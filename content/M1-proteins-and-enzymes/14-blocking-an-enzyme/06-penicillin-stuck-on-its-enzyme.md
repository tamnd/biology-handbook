---
title: Penicillin, stuck on its enzyme
---

In 1940 a group in Oxford was turning the substance of a mould into a medicine, penicillin. In the same year two of them, Edward Abraham and Ernst Chain, reported something that spoiled the joy. An extract of certain bacteria destroyed penicillin. There was an enzyme for it [@abraham1940].

So bacteria have enzymes that penicillin blocks, and other enzymes that take penicillin apart. Both kinds attack the same bond with a serine, and the first two steps are the same. The whole difference between a cured infection and a failed cure can lie in the third step.

## A wall that has to be knitted

A bacterium such as *Escherichia coli* lives in thin liquids, and water presses in from outside. What keeps it from bursting is a wall, a net around the whole cell. Its long threads are chains of sugars. Short peptides hang on them, and cross links between the peptides tie one thread to the next. When the cell grows, new threads have to be tied in.

The enzymes that tie the net work like chymotrypsin in Chapter 12, Inside the active site. Each short peptide ends with two D-alanines. The enzyme's serine attacks the bond between them. The last D-alanine leaves, and the rest of the peptide sits on the serine as an ester. So far this is an acyl-enzyme, as you know it. But now no water comes in. The amino group of a *neighbouring* peptide attacks instead. The two peptides are joined, the serine is free, and the net has one more knot.

A cell that goes on growing with too few knots gets a weak wall. In the end it bursts.

## Which end is which?

In 1965 Donald Tipper and Jack Strominger laid models of two molecules side by side: penicillin, and the end of the wall peptide [@tipper1965]. @fig:m1-14-wall-end shows what they saw.

::: figure fig:m1-14-wall-end {fig=m1-14-wall-end width=1 alt="Panel a, blue: the end of the wall peptide, a chain with two peptide bonds and a carboxylate at the end. Panel b, orange: penicillin G, the same chain tied into a ring of four atoms joined to a ring of five with a sulfur. In both a red bond joins the carbon with the double-bonded oxygen to the nitrogen."}
(a) The end of the wall peptide, with two D-alanines. (b) Penicillin G. The serine of the enzyme attacks the carbon at the red bond, and this bond opens. The wedges that show the arrangement in space are left out.
:::

Follow the chain from the left. First comes a group on a nitrogen, then a carbon with a hydrogen, then a carbon with a double-bonded oxygen, then the nitrogen of the bond that will be cut. Behind it comes a carbon that carries a carboxylate. The order is the same in both. Penicillin is a look-alike.

But it is a look-alike with a trap. In the peptide the red bond is in an open chain. In penicillin it is a part of a ring with four atoms, called a *beta-lactam*. This changes two things.

First, the bond is easier to open. Four atoms in a ring have to bend far from the angles that they would take in an open chain. And the nitrogen shares its lone pair less well, so this [[amide]] is less stable than others. Second, look at what happens to the piece that leaves. When the enzyme cuts the peptide, the last D-alanine drifts away and makes room. When it opens penicillin, the nitrogen is still tied to the rest by the other bonds of the rings. The leaving group cannot leave, and it is in the way of the next guest.

::: evidence ev:m1-14-same-serine (Does penicillin sit where the substrate sits?)
*Question.* Does penicillin bind to the active site, to the same atom as the substrate, or to some other place?

*Method.* Take an enzyme that cuts the last D-alanine from wall peptides, from a bacterium that lives in hot places. Mix one sample with radioactive penicillin and another with a radioactive substrate that carries a carboxylate and an ester in the place of the peptide bond. Stop the reaction, cut the protein into pieces, find the radioactive piece and read its sequence.

*Control.* The substrate is the control for the place. Where it is joined, there is the active site.

*Result.* Both were on one and the same amino acid, serine 36, and both as esters [@yocum1980].

*Rules out.* That penicillin acts from a pocket of its own. It is treated as a substrate, up to the point where the enzyme gets stuck.

*Open.* The enzyme studied is a relative of the ones that tie the net and is easier to purify. That the others behave in the same way had to be shown later, one by one.
:::

## Stuck, but for how long?

An ester on a serine can be cut by water. So the question is not whether the enzyme comes free, but when. This is a matter of a half-life.

One of the wall enzymes of *E. coli*, called penicillin-binding protein 5, frees itself rather fast for its kind. Half of the molecules have lost their penicillin after about 10 minutes [@nicholas2003]. A protein with which another bacterium senses penicillin keeps it far longer. Its rate constant is smaller than $4\times10^{-5}$ per second [@duval2003]. So half of it stays blocked for at least $0.693/(4\times10^{-5}) \approx 17{,}000$ seconds, about 4.8 hours.

The mark of aspirin stays for the life of the cell, and this one lasts from minutes to hours. The word "irreversible" covers both, and the useful question is always the same: is the enzyme back before the cell needs it? A bacterium that divides every half hour or so has no use for an enzyme that comes back tomorrow.

## The enzyme that gets free

And the enzyme of Abraham and Chain? It is called beta-lactamase. The common kind attacks the same bond of penicillin, also with a serine, and also has penicillin on this serine for a moment. Then it does what the wall enzymes cannot do. It brings in a water molecule, cuts the ester and is ready for the next one. The penicillin that comes out has an open ring and is harmless to bacteria.

How do we know that the third step is the point? In 1991 Hiroyuki Adachi and co-workers changed one amino acid of such an enzyme, glutamic acid 166. With alanine, glutamine or asparagine in its place the enzyme still took penicillin onto its serine. But it could not let go. With aspartic acid, which is an acid too but shorter, it let go slowly [@adachi1991].

Nature had made use of this point before. A soil bacterium, *Streptomyces clavuligerus*, makes clavulanic acid, which has a beta-lactam ring too. It is a weak antibiotic. But beta-lactamases attack it and get stuck on it [@reading1977]. Not each time: the enzyme TEM-1 cuts about 160 molecules for each one that finally blocks it [@drawz2010]. Such a blocker is called a *suicide inhibitor*, because the enzyme makes the block itself.

So a penicillin and a blocker of beta-lactamase are given together in some medicines. And bacteria have answered again, with other enzymes. How such changes come up and spread is the story of [[antibiotic-resistance>|antibiotic resistance]], which Volume B7 tells.

Why does penicillin leave our own enzymes in peace? Our cells have no such wall, and none of our proteins is made with D-alanine at its end. The best target of a blocker is an enzyme that the other one has and you have not.

::: check chk:m1-14-third-step
Put these three in order of the life of the acyl group on their serine, from short to long: a wall enzyme with penicillin, beta-lactamase with penicillin, beta-lactamase without glutamic acid 166 with penicillin. Say what the order depends on.
:::
