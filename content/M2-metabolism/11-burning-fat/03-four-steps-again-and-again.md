---
title: Four steps, again and again
---

You have a stick of sixteen squares of chocolate, and you may break it only at one end. Do you snap off one square at a time, or two, or do you break the stick in the middle? A cell meets the same question with a chain of 16 carbon atoms. In 1904 Franz Knoop, a young chemist, found a way to ask.

## A mark at the far end

Marked atoms did not exist yet. So Knoop took a mark that a chemist of the time could find again: a benzene ring. Dogs cannot burn the ring. He joined it to the far end of short fatty acids, gave them to dogs with their food, and looked in the urine for whatever was still hanging on the ring [@knoop1904].

Suppose that the body takes off *one* carbon atom at a time from the acid end. Then every chain, long or short, shrinks until one carbon is left on the ring. Suppose that it takes off *two* at a time. Then an odd chain ends with one carbon on the ring, and an even chain ends with two.

::: evidence ev:m2-11-knoops-dogs (One carbon at a time, or two?)
*Question.* In which pieces is a fatty acid cut?

*Method.* Knoop fed dogs fatty acids that carried a benzene ring at the far end, and searched the urine for the ring with its rest.

*Predictions.* One at a time: the same product from all chains. Two at a time: one product from odd chains and another from even chains.

*Control.* The ring itself stays whole in the dog, so it can be found again. The two kinds of chain, odd and even, are the control for each other: same animal, same ring, one carbon more or less.

*Result.* Phenylvaleric acid, with five carbon atoms in its chain, came out as hippuric acid. That is the ring with *one* carbon, which the body has joined to the amino acid glycine. Phenylbutyric acid, with four, came out as phenaceturic acid: the ring with *two* carbons, again joined to glycine [@knoop1904; @houten2010].

*Rules out.* The removal of one carbon at a time. And a cut at any place, for then each chain would give a mixture.

*Open.* What becomes of the two carbons? Knoop could not see them. And do chains without a ring go the same way? Henry Dakin took up the question soon after and confirmed the result [@dakin1909].
:::

In @fig:m2-11-knoop the cut lies between the second and the third carbon atom. The third one was called the *beta* carbon in the old way of counting, which begins beside the acid group. So the path got its name.

::: figure fig:m2-11-knoop {fig=m2-11-knoop width=1 alt="Two rows of drawings. Upper row: a benzene ring with a chain of five carbon atoms, two cuts, after carbon 2 and after carbon 4, and what is left: the ring with one carbon atom, found as hippuric acid. Lower row: a ring with a chain of four, one cut after carbon 2, and what is left: the ring with two carbon atoms, found as phenaceturic acid. The last column has the other idea, one carbon at a time: the ring with one carbon atom in both rows."}
Knoop's test. Carbon 1 is the acid end. The dashed lines are the cuts. The body joins glycine to what is left over, and this is not drawn. The lower row decides, because there the two ideas predict different things.
:::

::: definition def:m2-11-beta-oxidation (Beta oxidation) {lean="none: a name of a pathway, not a statement of mathematics"}
**Beta oxidation** is the path that shortens a fatty acid on coenzyme A by two carbon atoms in each round. The third carbon atom, the beta carbon, is oxidized, and the first two leave as acetyl-CoA.
:::

::: check chk:m2-11-six-carbons
Knoop gives a dog a fatty acid with six carbon atoms and a ring at the far end. How many cuts are made, and what do you expect in the urine? Which result would have saved the idea of one carbon at a time?
:::

## One round in four steps

Why oxidize the beta carbon first? A bond between two plain carbons is hard to cut. A bond next to a C=O group is easier, because that group can take up the electrons of the broken bond (Volume F3, Carbon beside a carbonyl). In the fatty acid there is a C=O at carbon 1 and none at carbon 3. After three steps there is one at carbon 3 as well, and the fourth step cuts between them (@fig:m2-11-four-steps).

::: mechanism mech:m2-11-one-round (One round of beta oxidation)
1. An *acyl-CoA dehydrogenase* takes one hydrogen atom from carbon 2 and one from carbon 3. They go to FAD, which sits firmly in the enzyme and becomes $\mathrm{FADH_2}$. A double bond is left between the two carbons, of the *trans* kind. The next proteins take the electrons from $\mathrm{FADH_2}$ and bring them to the respiratory chain.
2. An *enoyl-CoA hydratase* adds water to the double bond. The OH group goes to carbon 3 and the hydrogen to carbon 2. One mirror form is made, called L.
3. A second dehydrogenase takes a hydride ion from carbon 3 and gives it to $\mathrm{NAD^+}$. One proton leaves. Carbon 3 is now a C=O group.
4. A *thiolase* cuts. The sulfur of a cysteine attacks carbon 3, and the bond between carbons 2 and 3 breaks. Carbons 1 and 2 leave as acetyl-CoA. A new coenzyme A takes the chain, which now begins at the old carbon 3.

::: figure fig:m2-11-four-steps {fig=m2-11-four-steps width=1 alt="Five rows with four bent arrows between them, numbered 1 to 4. Each row shows three carbon atoms of a chain with a hexagon S, coenzyme A, at the right end; carbon 3 is full. 1: FAD becomes FADH2, and carbons 3 and 2 have a double bond. 2: water comes in, and carbon 3 has an OH. 3: NAD becomes NADH, and carbon 3 has a double-bonded oxygen. 4: coenzyme A comes in, and the chain is cut between carbons 3 and 2: carbon 3 is now the end of a shorter chain on coenzyme A, and carbons 2 and 1 are acetyl-CoA."}
Follow the full disc, carbon 3. It begins as a plain carbon in the chain and ends as the new acid end. R is the rest of the chain. The arrow numbers are the steps.
:::
:::

The first three steps have a cousin in Chapter 6, The citric acid cycle.

::: compare cmp:m2-11-two-cousins (The same three moves in two paths)
| | Beta oxidation | Citric acid cycle |
| --- | --- | --- |
| two hydrogen atoms to FAD, a double bond appears | acyl-CoA to enoyl-CoA | succinate to fumarate |
| water is added | enoyl-CoA to hydroxyacyl-CoA | fumarate to malate |
| a hydride to NAD, a C=O appears | hydroxyacyl-CoA to oxoacyl-CoA | malate to oxaloacetate |
| the carbon chain is cut or joined | thiolase cuts it | citrate synthase joins an acetyl group |
:::

If you learn the three moves once, you know six reactions.

## Round after round

The shortened chain is again an acyl-CoA. It goes back to step 1, each time two carbons shorter, as @fig:m2-11-spiral draws for palmitate.

::: figure fig:m2-11-spiral {fig=m2-11-spiral width=1 alt="Left: a spiral that runs clockwise and inwards in seven rounds. Where it passes the top it has the numbers 16, 14, 12, 10, 8, 6, 4 and 2. At the lower left each round has a small coloured pair of discs. Right: a chain of 16 numbered carbon atoms folded into eight rows of two. Dashed lines between the rows are the cuts 1 to 7. The first pair is carbons 1 and 2, the last pair 15 and 16."}
Palmitate in seven rounds. Left: the numbers are the carbon atoms that are still in the chain, and each coloured pair is an acetyl group that leaves. Right: the same chain with its cuts. The last cut makes two pairs at once.
:::

::: example ex:m2-11-how-many-rounds (How many rounds for a chain of n carbon atoms?)
*Pieces.* The chain ends as pieces of two carbons, so an even chain of $n$ carbon atoms gives $n/2$ acetyl-CoA.

*Cuts.* To cut a stick into $n/2$ pieces you need one cut less than there are pieces: $n/2 - 1$ rounds.

*Palmitate.* $n = 16$ gives 8 acetyl-CoA and 7 rounds. Each round gives one $\mathrm{FADH_2}$ and one NADH, so there are 7 of each:

$$ \mathrm{palmitoyl\text{-}CoA + 7\,CoA + 7\,FAD + 7\,NAD^+ + 7\,H_2O \rightarrow 8\,acetyl\text{-}CoA + 7\,FADH_2 + 7\,NADH + 7\,H^+}. $$

*A common slip.* Eight pieces do not mean eight rounds. The last round leaves two pieces.
:::

Not every fat fits this neat picture. Oleate has a double bond where the path does not expect it, and one extra enzyme moves it to the right place. The longest chains, such as those of 26 carbon atoms, are first shortened in the peroxisome [@houten2010]. An odd chain ends with three carbons, propionyl-CoA, and @sec:can-fat-become-sugar will need that.

Some babies are born without the enzyme that does step 1 for chains of middle length [@houten2010]. They are well as long as they are fed often, and a long night with a fever can put them in danger. Chapter 16, When one step fails, begins with the drop of blood that finds them.

## The active two carbons

What did Knoop's missing two carbons become? Free acetic acid hardly reacts by itself, so some *active acetate* had to exist. Fritz Lipmann found coenzyme A in 1946. In 1951 Feodor Lynen and Ernestine Reichert in Munich showed that active acetate is an acetyl group bound to the sulfur of this coenzyme [@lynen1951]. And Eugene Kennedy and Albert Lehninger had shown in 1949 that the whole path runs in mitochondria [@kennedy1949]. With that the road from a droplet to the citric acid cycle was closed, almost fifty years after the dogs.
