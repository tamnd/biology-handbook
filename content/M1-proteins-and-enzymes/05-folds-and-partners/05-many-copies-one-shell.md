---
title: Many copies, one shell
---

Leave a nail in the rain, and rust grows on it. Your liver keeps something much like rust all the time, and it keeps it in a box. The box is ferritin, a hollow ball of protein. Free iron ions in a cell do harm, because they make reactive forms of oxygen. In the ball up to 4,500 of them lie packed as a mineral, out of the way until they are needed [@harrison1996].

## A box of 24 equal walls

The ball is built from 24 chains. In people there are two kinds, heavy and light, so like each other that they can take each other's place. Each chain folds into a bundle of four long helices with a short fifth one. @fig:m1-05-ferritin-shell shows the ball, whole and cut open.

::: figure fig:m1-05-ferritin-shell {fig=m1-05-ferritin-shell width=1 alt="Panel a: one ferritin chain, a bundle of four long helices with a short fifth helix at one end. Panel b: the whole ball of 24 such chains seen from outside, one of them in a strong colour and the others grey, with four chains meeting round the middle. Panel c: the ball cut in half, so that a round hollow is visible. Two bars below it give the width of the hollow, 8 nanometres, and of the ball, 13 nanometres."}
Human ferritin, drawn from the coordinates of entry 1FHA [@lawson1991]. (a) One chain. (b) The ball of 24 chains, with one chain marked. (c) The same ball with the front half taken away. The iron mineral of the hollow is left out, and so are the side chains, which reach a little farther out than the rods.
:::

Look for the pattern. Four chains meet round the point in the middle of panel (b). There are six such places, one on each side of the ball, as the six faces of a dice. At eight other places three chains meet, as at the corners of a dice. All 24 chains stand in the same situation: the neighbours of one are the neighbours of each.

Why does this matter? Because a single type of part with the right patches on its surface is enough. No plan of the ball is stored anywhere. Each chain folds, each patch meets its counterpart, and when 24 have joined, no patch is left over. The ball is closed, and growth stops.

::: example ex:m1-05-iron-in-the-box (How dense is the store?)
The hollow is about \qty{8}{nm} wide. Its volume is
$$ V = \frac{4}{3} \times 3.14 \times (\qty{4}{nm})^3 = \qty{268}{nm^3}. $$
With 4,500 iron ions, each has
$$ \frac{268}{4{,}500} = 0.060 $$
cubic nanometres. A cube of this volume has a side of \qty{0.39}{nm}. That is about the distance between neighbours in a solid. As a solution it would be 28 moles in a litre, and no dissolved iron salt comes near that. So the iron must lie there as a solid.
:::

## Why many small parts and not one large one?

One chain of $24 \times 182 = 4{,}368$ residues could also fold into a large hollow thing. Three facts speak for the small part in many copies.

*Less text.* The gene for a chain of 183 amino acids needs 549 letters. A gene for the whole ball in one chain would need about 13,000. Francis Crick and James Watson used this argument in 1956 for the shells of small viruses, before anybody had seen one in detail [@crick1956].

*Fewer spoiled molecules.* The ribosome puts in a wrong amino acid about once in 1,000 to 10,000 places [@drummond2009]. Take one in 2,000. A chain of 182 residues comes out without a mistake with the chance $(1 - 1/2{,}000)^{182} = 0.91$. For a chain of 4,368 residues the chance is $0.11$. The number of mistakes for each ball is the same in both cases. The gain is another one. A small chain that is spoiled so badly that it does not fold stays out of the ball, and a good one takes its place. A bad stretch in a long chain spoils the whole.

*Growth by copying.* When a gene is changed so that a patch on the surface fits a patch on the same protein, copies begin to stick together. One change acts at once in all copies. That makes it easier for selection to find a ring or a ball of equal parts than one of unequal parts.

None of this says that a large single chain is impossible. Titin exists. With one wrong place in 2,000 a titin molecule carries about 17 mistakes [@drummond2009]. So hardly two of your titin molecules are alike, and they work all the same, because one bad bead does not spoil the string.

## How do we know? Shuffling the parts

Now to your second prediction. Lactate dehydrogenase is an enzyme of heart, muscle and liver that turns pyruvate into lactate and back. If you put an extract of beef tissue on a gel in an electric field, the enzyme does not make one band. It makes five.

::: evidence ev:m1-05-five-bands (Why five bands and not one?)
*Question.* Are the five bands five different proteins with five genes, or are they combinations of a few parts?

*Method.* Clement Markert took the two outermost forms, number 1 and number 5, in equal amounts. The mixture was frozen in strong salt water, which takes the enzyme apart into its chains, and then thawed [@markert1963]. The parts could join again as chance would have it.

*Control.* The mixture held only the two outermost forms at the start. So any band between them after the thaw must be new. Nature gave a second test in the same year. In the blood of a person with a changed form of one of the two chains, the bands 1, 2, 3 and 4 were split into five, four, three and two [@boyer1963].

*Result.* All five bands were there after the thaw, in the proportions 1 to 4 to 6 to 4 to 1.

*Rules out.* Five separate proteins, because none can turn into another in the freezer. Also a molecule of two chains, which would give three bands, and one of three chains, which would give four.

*Open.* Chance explains the test tube. In the tissues the proportions are different, because heart and muscle make the two chains in different amounts.
:::

@fig:m1-05-five-bands shows where the numbers come from. Call the two chains H and M, after heart and muscle. Four places are to be filled. Each is H or M with equal chance, as with a coin thrown four times. There are $2 \times 2 \times 2 \times 2 = 16$ equal cases.

::: figure fig:m1-05-five-bands {fig=m1-05-five-bands width=1 alt="Left: a gel with two lanes. The lane before freezing has two bands, one at the top and one at the bottom. The lane after the thaw has five bands, thickest in the middle. Right: beside each of the five bands four circles stand for the four chains, from four dark circles with a cross through mixed ones to four white circles. A bar for each shows the number of cases out of 16: 1, 4, 6, 4 and 1."}
Two kinds of chain, four places. Left, the bands before the freezing and after the thaw, drawn after the description of the experiment and not a photograph. Right, the make-up of each band and the number of equal cases out of 16. A circle with a cross is one kind of chain, and a plain circle the other.
:::

One case is HHHH and one is MMMM. Four cases have a single M, for it can stand in four places. Four have a single H. The other $16 - 1 - 4 - 4 - 1 = 6$ have two of each. So the most common molecule is the mixed one, and your prediction for the number of kinds should have been five.

::: example ex:m1-05-unequal-mix (More of one chain than of the other)
A muscle makes three M chains for each H chain. (The ratio is made up.) The chance of an M is then 0.75 at each place. The chance of four M is
$$ 0.75^4 = 0.316 $$
and that of three M and one H is
$$ 4 \times 0.75^3 \times 0.25 = 0.422 $$
Together these two make $0.316 + 0.422 = 0.738$, about three quarters of all molecules. The pattern of the bands therefore tells which chains a tissue makes.
:::

::: check chk:m1-05-dimer-bands
Another enzyme has two kinds of chain that join in pairs, by chance and in equal amounts. How many bands do you expect, and in which proportions?
:::

::: check chk:m1-05-closed-or-open
A protein has two patches that fit each other. In one form the patches stand so that four copies close a ring. In a changed form they stand a little straighter. What may the changed copies build?
:::
