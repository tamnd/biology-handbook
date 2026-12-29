---
title: One link at a time
---

A strip of tickets is easy to read, however long it is. Tear off the first ticket, read it, tear off the next. The rest of the strip stays whole, with a fresh end each time. With Sanger's yellow tag, the acid had to destroy all the rest.

Pehr Edman, a Swedish chemist, found a tag that works like the tickets. The paper came out in 1950 [@edman1950].

## A tag that takes one residue with it

The reagent is phenyl isothiocyanate, a benzene ring that carries the group N=C=S. It binds to a free amino group in a mild base, as Sanger's reagent did. The new thing is what happens next. In acid *without water* the sulfur of the tag turns round and attacks the first peptide bond of the chain. This bond breaks and no other, because no other one has the sulfur beside it. And without water there is no hydrolysis of the rest.

@fig:m1-03-edman-strip shows one round.

::: mechanism mech:m1-03-edman (The Edman degradation, one round)
1. **Couple.** In a mild base the free amino group of the first residue attacks the carbon of the N=C=S group. The tag now sits on the first residue.
2. **Cut.** In dry acid the sulfur of the tag attacks the carbonyl carbon of the first residue. A ring of five atoms forms, and the first peptide bond breaks.
3. **Part.** The ring with the first residue is taken out with a solvent. The chain stays behind. It is one residue shorter, and it has a new free amino group.
4. **Name and repeat.** The ring turns into a more stable form, and its speed on a column tells which residue it holds. The shorter chain goes back to step 1.

::: figure fig:m1-03-edman-strip {fig=m1-03-edman-strip width=1 alt="Four panels. Panel 1: a benzene ring with N double bond C double bond S above the amino end of a chain, H2N, CH with R1, C double bond O, NH, chain. A curved arrow runs from the nitrogen of the chain to the carbon between N and S. Panel 2: the tag is joined to the first residue, and a curved arrow runs from the sulfur to the carbon of the C double bond O. Panel 3: a ring of five atoms with S, C, N, CH with R1, and C double bond O carries the NH and the benzene ring. Beside it is the shorter chain, H2N, CH with R2, C double bond O, NH, chain. Panel 4: four rows of beads, each one bead shorter than the row above, and the bead that left stands at the side with its letter: F, V, N."}
:::
:::

The whole round is called a cycle. Each cycle gives one letter.

::: definition def:m1-03-edman-degradation (Edman degradation) {lean="none: the name of a chemical method"}
The **Edman degradation** is a method that takes one residue at a time from the amino end of a chain and leaves the rest whole. So the residues can be named one after the other.
:::

Each residue leaves with its own side chain R, so the letters can be told apart: a leucine ring runs differently from a glycine ring. In 1967 Edman and Geoffrey Begg described a machine that did all steps by itself. It ran more than 15 cycles in 24 hours, and it read the first 60 residues of a myoglobin from a whale [@edmanbegg1967].

## Why it stops

If each round worked perfectly, you could read a chain of a thousand residues. It does not. In each cycle a few chains miss a step. They fall behind, and from then on they give the letter of the round before. So the true signal gets weaker, and the wrong letters get stronger.

::: example ex:m1-03-edman-yield (How far can you read?)
The machine of 1967 reached a yield of over 98 percent in each cycle. Take 0.98. After the first cycle 0.98 of the chains are in step, and after the second $0.98 \times 0.98$. After 60 cycles it is
$$ 0.98^{60} = 0.30. $$
Three chains in ten are still in step. The others are late by one, two or more letters.

Now change the yield by a single percent. With 0.97 there are $0.97^{60} = 0.16$ in step, and with 0.99 there are $0.99^{60} = 0.55$. @fig:m1-03-edman-yield draws all three. If you can read as long as 30 percent are in step, then 0.97 takes you to residue 39, 0.98 to residue 59 and 0.99 to residue 119.
:::

::: figure fig:m1-03-edman-yield {fig=m1-03-edman-yield width=1 alt="A chart with the number of cycles from 0 to 120 on the horizontal axis and the share of chains in step from 0 to 1 on the vertical axis. Three curves fall from 1. The one for a yield of 0.97 is lowest, the one for 0.98 is in the middle and the one for 0.99 is highest. A dashed horizontal line stands at 0.3. The three curves cross it at about 40, 60 and 120 cycles."}
The share of chains that are still in step, calculated from three yields for one cycle. The dashed line at 0.3 is a rough limit for reading.
:::

So for a long protein the old plan comes back. Cut the chain with trypsin, read each piece with the machine, cut a second sample with another enzyme, and put the pieces in order by their overlaps. In this way C. H. W. Hirs, Stanford Moore and William Stein worked out ribonuclease, the first enzyme whose sequence was known [@hirs1960].

The reagent also needs a free amino group at the first residue. Many proteins of our own cells carry an acetyl group there. Then the round does not even start, and the machine reads nothing.

::: check chk:m1-03-edman-first-three
The machine gets the B chain of insulin. Which three letters come out first? And which ones come if you feed it whole insulin, with both chains, after the bridges are broken?
:::

::: check chk:m1-03-late-chains
In cycle 20 of a run the machine shows a strong signal for glycine and a weak one for arginine. In cycle 19 arginine was strong. What is the weak signal, and will it be weaker or stronger in cycle 40?
:::
