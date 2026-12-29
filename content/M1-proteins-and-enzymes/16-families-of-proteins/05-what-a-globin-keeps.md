---
title: What a globin keeps
---

Go back to the pink nodule from the first page. In a laboratory the protein of the yellow lupin, *Lupinus luteus*, was made to form crystals, and X-rays gave the place of each atom [@harutyunyan1995]. Now take the first fold that anybody saw, the myoglobin of the sperm whale, *Physeter macrocephalus* [@watson1969]. A computer turns the lupin chain and moves it until it lies on the whale chain as well as it can.

It lies well. You can pair 143 amino acids of the two chains, in their order. The distance of a pair is 0.25 nm, as a root mean square, a mean in which large distances count more. The step from one amino acid to the next is longer, 0.38 nm. And now look at the letters. Of the 143 pairs only 21 show the same amino acid. That is 15 percent. In Section 1 luck gave 28 for a pair of this length.

@fig:m1-16-globin-folds shows it. Two chains with few letters in common run along the same path through space.

::: figure fig:m1-16-globin-folds {fig=m1-16-globin-folds width=1 alt="Two drawings side by side. Panel a: sperm whale myoglobin as a ribbon of eight helices round a dark haem. Eight numbered dots mark the amino acids that are the same in four globins: Leu 2, Val 10, Trp 14, Pro 37, Phe 43, His 64, Val 68 and His 93. Phe 43, His 64, Val 68 and His 93 stand near the haem. Panel b: the paths of three chains as thin lines laid on each other, whale myoglobin, human beta chain and lupin leghaemoglobin. The three lines run side by side through all helices and part a little in the loops."}
One fold, many letters. (a) Myoglobin of the sperm whale. The dots are eight places at which it holds the same amino acid as the human alpha chain, the human beta chain and the lupin protein. (b) Three of the chains laid on each other. Drawn from the coordinates of entries 1MBN [@watson1969], 2DN2 [@park2006] and 1GDJ [@harutyunyan1995].
:::

## Eight places out of 134

Take four globins: whale myoglobin, your alpha chain, your beta chain and the lupin protein. When they are laid on each other, 134 places have an amino acid from all four. How many hold the same letter in all four? The computer finds seven, and an eighth belongs with them. It is the histidine that holds the iron, place 93 of myoglobin. The one of lupin lies 0.13 nm from it, but the computer must keep the order of both chains and paired it with the place next door. So count eight.

Four of the eight stand round the haem, and their work is known. The histidine at place 93 holds the iron. The histidine at place 64 stands on the other side, where the oxygen comes in. A phenylalanine, place 43, and a valine, place 68, press against the flat ring.

The other places have changed in at least one of the four. But they have not changed freely. Look at them again and ask a simpler question: is the side chain oily or not? At 33 of the 134 places all four chains have an oily one, with alanine, cysteine and tyrosine counted as oily. The letter was swapped, leucine for valine, phenylalanine for isoleucine, and the character stayed. These places lie mostly inside, between the helices. You know why from Chapter 6, The sequence holds the fold: oily side chains gather away from water, and this holds a fold together.

## Why the fold lasts longer than the letters

Follow one gene through time. In each generation chance changes a few letters somewhere in the genome. What happens to a change in a globin gene?

1. A change on the outside, one polar side chain for another, often makes no difference to the work. By chance it can spread to all members of the species.
2. A change inside, a large ring where a small valine sat, pushes the helices apart. The chain folds badly. A carrier may have poor blood and leave fewer children. Such a change is lost sooner or later.
3. A change inside can also be small, valine for isoleucine. The helices move by a fraction of a nanometre, and the molecule still works. Later a neighbour changes and fills the gap.

So changes that break the fold vanish, and changes that spare it add up. The letters drift, and the fold stays nearly where it was. Carriers of a broken one left fewer descendants, and we see only what is left.

::: principle prin:m1-16-fold-lasts (The fold outlasts the letters) {scope="proteins of one family that still do work which needs the fold" evidence=ev:m1-16-many-globins}
When two proteins part from one ancestor, their sequences move apart faster than their folds. So a shared fold can still show a relation when the letters no longer do.
:::

## Two hundred and twenty-six globins

Does the pattern hold for the whole family?

::: evidence ev:m1-16-many-globins (What do all globins have in common?)
*Question.* Which places of a globin decide the fold?

*Method.* Donald Bashford, Cyrus Chothia and Arthur Lesk collected the 226 globin sequences that were known. They used the known crystal structures to line up the chains, and looked at each place of the fold in turn.

*Observation.* The work compares proteins that exist, so there is no group that people set up. The surface takes the part of a control. It lies in the same molecules, for the same time, and it is not packed.

*Result.* The chains have from 132 to 157 amino acids, and 102 places are common to all. Some pairs agree at only 16 percent of the places. Only two amino acids stay the same in the whole set. But 32 places inside the molecule almost always hold an oily side chain. Another 32 places at the surface almost always hold a side chain with a charge, a polar one or a small one [@bashford1987].

*Rules out.* The idea that a fold needs one certain sequence. It also rules out the opposite, that any sequence would do.

*Open.* The list says what globins have in common. It does not say whether each entry of the list is needed for the fold, or was handed down with no need.
:::

The eight places of our four chains are down to two when you ask 226. With more chains the list gets shorter. So take care before you say "all globins".

## How far do folds drift?

Folds do change, only slowly. Cyrus Chothia and Arthur Lesk measured it in 1986 on pairs of related proteins. They laid the main chains on each other and asked how far apart they lie in the common core. The more letters differ, the further apart the chains lie, and the rise gets steeper [@chothia1986].

In words: the distance starts at 0.04 nm for equal sequences and grows by a fixed factor for each step of difference. With $H$ for the share of places that differ and $\Delta$ for the distance, their curve is $\Delta = 0.040\,e^{1.87H}$, in nanometres.

::: example ex:m1-16-fold-drift (How far apart are beta and myoglobin?)
The human beta chain and whale myoglobin can be paired at 143 places, and 107 of these differ. So $H = 107/143 = 0.748$. The curve gives
$$ \Delta = 0.040\,e^{1.87H} = 0.162, $$
in nanometres. Measured on the coordinates, the distance is 0.153 nm. Three quarters of the letters have changed, and the chain has moved by about the length of one bond between two carbon atoms.
:::

So two proteins that share a fold and hardly a letter *can* still be related, like whale and lupin. But is a shared fold enough? For that you need a case in which life found one solution twice. The next section has one.

::: check chk:m1-16-inside-outside
A globin gene has two changes. One puts a lysine in place of a leucine inside the molecule. The other puts an arginine in place of a lysine on the surface. Which of the two is more likely to spread to a whole species, and why?
:::
