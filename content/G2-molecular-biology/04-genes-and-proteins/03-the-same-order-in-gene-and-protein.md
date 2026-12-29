---
title: The same order in gene and protein
---

A gene is a line, and a protein chain is a line. One changed point in the first line gave one changed point in the second. That is a single pair of points, and through a single pair you can draw anything. What you want is a gene with many changes, all of them placed on a map, and its protein read from end to end.

## Two lines, one question

In the early 1960s nobody could read the letters of a gene. But its *map* could be made. Seymour Benzer had shown with a phage that two mutations inside one gene can be parted by a cross, and that the frequency of the parting tells how far apart they lie [@benzer1959]. Volume G1 tells how such a [[fine-structure-map|fine map]] is made.

So there are two orders to compare. One is the order of the mutant sites along the gene, from crosses. The other is the order of the changed amino acids along the chain, from fingerprints and sequences. The first is found without looking at the protein, and the second without looking at the gene. What could the comparison show?

::: compare cmp:g2-04-rival-orders (Three ideas of how a gene fixes a chain)
| | First: the gene is read from one end to the other | Second: the gene is a mould for the *folded* protein | Third: any part of the gene can act on any part of the chain |
| --- | --- | --- | --- |
| Order of the sites in the gene | the same as in the chain | sites that touch in the fold lie together | no order |
| Distance | far apart in the gene, far apart in the chain | far apart in the chain can be close in the gene | no rule |
:::

The second idea is not silly. A protein works as a folded body. If the gene were a mould of this body, amino acids from distant parts of the chain would be neighbours in the gene.

## Many mutants of one enzyme

Charles Yanofsky and his group at Stanford chose an enzyme of *Escherichia coli* that makes the amino acid tryptophan. The enzyme has two kinds of chain, and the smaller one, with 268 amino acids [@uniprottrpa], was then called the A protein. Its gene is *trpA*. A mutant without a working A protein can grow only if you feed it tryptophan or a precursor, so mutants are easy to find.

::: evidence ev:g2-04-colinear (Do the gene and the protein run in the same order?)
*Question.* Do the sites of mutations in *trpA* lie in the same order as the amino acids that they change?

*Predictions.* See @cmp:g2-04-rival-orders. The first idea says the same order throughout. The third says that one order is as good as any other.

*Method.* The group collected mutants that make an A protein with one wrong amino acid. For the gene they crossed the mutants in pairs, with a phage that carries pieces of DNA from cell to cell, and made a map. For the protein they made fingerprints, found the piece that differed, and read it [@yanofsky1964].

*Control.* The two orders came from two independent kinds of experiment. The A protein of the wild type, treated in the same way, showed which spot had moved.

*Result.* The sites have the same order in the gene and in the chain. In 1967 the whole chain had been read, and the order held from one end to the other [@yanofsky1967]. Close sites changed close amino acids, and distant sites changed distant ones.

*Rules out.* A gene that is a mould for the folded protein, and a gene without order.

*Open.* Distances on the map agree only roughly with distances in the chain. How the order is carried from DNA to protein is not shown.
:::

@fig:g2-04-colinear-map shows the two lines, one above the other. Follow the lines from the gene to the protein, and look for two that cross.

::: figure fig:g2-04-colinear-map {fig=g2-04-colinear-map width=1 alt="Two horizontal bars. The upper one is the gene with ten marks in even steps, named A3, A33, A446, A487, A223, A23, A46, A187, a pair A78 and A58, and A169. The lower bar is the chain of 268 amino acids drawn to scale, with ticks at 1, 50, 100, 150, 200 and 268 and marks at the places 49, 175, 177, 183, 211, 213, 234 and 235. Lines join each mark of the gene with its place in the chain, and no two lines cross. A3 and A33 lead to the same place, and so do A23 and A46, and A78 and A58."}
The gene *trpA* and its protein. The sites in the gene are drawn in their order on the map and in even steps, not to scale. The places in the chain are to scale, counted with the first methionine. No two lines cross. The names are those of the mutants.
:::

::: example ex:g2-04-order-by-chance (Could the order be luck?)
*Read the figure.* Eight different places of the chain are hit: 49, 175, 177, 183, 211, 213, 234 and 235. If the sites had no order, any order of the eight would be equally likely. *How likely is the same order by luck?*

Eight things can be put in a row in $8! = 40320$ ways. A map from crosses has no left and right of its own, so both the order and its mirror image count as a hit. The chance is
$$ \frac{2}{40320} = \frac{1}{20160}. $$

*Compare.* That is about as likely as throwing heads 14 times in a row, which has a chance of 1 in 16,384. Luck is a poor explanation. Note what the count assumes: that the eight places are independent of each other under the idea "no order".
:::

Now we can name what the figure shows.

::: definition def:g2-04-colinearity (Colinearity) {lean="none: a term of biology"}
A gene and its polypeptide show **colinearity** when the sites of changes in the gene lie in the same order as the amino acids that they change in the chain.
:::

## Is the scale the same too?

Order is one thing, distance another. The map is made of crosses, and its unit is the [[map-unit]]: one unit is a frequency of 1 percent. If crossing over is equally likely everywhere, one amino acid should be worth the same length of map in each part of the gene.

::: example ex:g2-04-ends-of-the-gene (Testing the scale at the two ends)
Between A3, at place 49, and A169, at place 235, there are $235 - 49 = 186$ amino acids. Yanofsky's group found about 0.015 map units for each amino acid in this stretch, so it is about $186 \times 0.015 = 2.8$ units long.

*Predict the ends.* Before place 49 there are 48 amino acids, and that should be $48 \times 0.015 = 0.72$ units. After place 235 there are $268 - 235 = 33$, and that should be $33 \times 0.015 = 0.50$ units.

*Compare.* The measured ends were about 0.7 units on the left and about 0.5 units on the right [@yanofsky1967]. So the scale that fits the middle fits the ends as well, to within the error of the crosses.
:::

This works well as an average, and it can fail for one pair. Crosses with the mutant A446, for instance, gave distances that were too short. A map of crosses is a map of *events*, and some letters invite the event more than others. So trust the order more than the lengths.

## Two sites for one amino acid

Look again at @fig:g2-04-colinear-map. The mutants A23 and A46 lie at different sites of the map, one next to the other. Yet both change the same amino acid, the glycine at place 211: to arginine in A23, and to glutamic acid in A46. What does this say?

If two sites can be parted by a cross and still concern one amino acid, then one amino acid is written with *more than one letter* of DNA. This follows from a map and a protein, without any reading of DNA. How many letters there are, and which ones, is the subject of Chapter 7, The genetic code.

## A second gene, by another road

In the same year a group in Cambridge, England, came to the same end by another way. Anand Sarabhai, Antony Stretton, Sydney Brenner and Antoinette Bolle worked with the protein that forms the head of phage T4 [@sarabhai1964]. Their mutants did not change an amino acid. In them the chain *stopped* too early.

The logic is short. If a chain grows from one end, a mutation that stops it leaves a piece, and the piece is longer when the site is further along. So the order of the sites on the map must be the order of the lengths. It was. Two groups, two organisms and two kinds of mutation gave one answer, and that makes it much stronger than either could be by itself.

::: principle prin:g2-04-one-gene-one-chain (One gene, one order of amino acids) {scope="genes that code for proteins; in cells with a nucleus one gene can give several chains, because its message can be joined in more than one way" evidence=ev:g2-04-colinear lean="none: a statement about cells, found by experiment"}
The order of the letters in a stretch of DNA fixes the order of the amino acids in a polypeptide chain. The two orders run in the same direction.
:::

## Near in the chain, or near in the fold?

The mould idea lost, but it had seen something true. Look at the places once more: 49, then a wide gap, then 175 to 183, then 211 to 235. Why are the mutants in these few places and not all over the chain?

Now that the folded chain is known, you can look [@nishio2005]. @fig:g2-04-trpa-fold shows it. The places 49, 175, 177, 211, 213, 234 and 235 all lie round one pocket, the place where the enzyme does its work. Place 49 and place 234 are 185 amino acids apart in the chain, and 0.9 nanometres apart in the fold.

::: figure fig:g2-04-trpa-fold {fig=g2-04-trpa-fold width=1 alt="Panel a: the course of the protein chain of the A protein drawn as a winding tube that gets darker from the first to the last amino acid. Seven coloured balls, marked 49, 175, 177, 211, 213, 234 and 235, crowd round a hollow in the middle. An eighth ball, 183, lies outside this ring. Panel b: the same chain stretched out as a line, with the same balls: 49 stands far to the left, and the others lie in the right half."}
One chain, seen twice. (a) The folded A protein, drawn from the measured places of its amino acids. Seven of the eight places crowd round one pocket. (b) The same chain as a straight line. The gene keeps the order of (b) and knows nothing of (a).
:::

So the reason for the crowding is a filter. A mutant is found only if the enzyme fails, and the enzyme fails most easily when its pocket is hit. The gene does not store the fold. It stores the order, and the chain folds by itself, as Volume M1 shows.

::: pitfall pit:g2-04-order-not-length (Same order does not mean same length)
In a bacterium three letters follow three letters without a gap. In most human genes there are long stretches in between that the message leaves out. The order of the amino acids still agrees with the order in the gene. But two neighbours in the chain can lie hundreds of letters apart. In human beta-globin the amino acids 105 and 106 are neighbours, and in the gene 850 letters stand between them. Chapter 6, RNA processing, shows how this works.
:::

::: check chk:g2-04-crossed-lines
Suppose that A187 had turned out to change place 60. What would you see in @fig:g2-04-colinear-map? Name two errors of the experiment that you would look for before you gave up the first idea.
:::
