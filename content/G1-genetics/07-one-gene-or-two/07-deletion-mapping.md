---
title: Deletion mapping
---

The fine-structure map was built from pairwise crosses, and that is slow work. To place one new mutant among a few hundred known sites by crossing it against each one, in turn, would take a few hundred crosses for every mutant, and Benzer had thousands of mutants. He found a far quicker way, using another type of mutation: the deletion. A deletion is not a change at one point but the loss of a whole stretch of the gene, from one place to another. Deletions behave in two ways that make them perfect rulers.

First, a deletion cannot turn back. A point mutation can revert, because the single change can change again to the original, and this reversion is the background that every count must subtract. A deletion has lost a length of the gene outright, with nothing left to change back, so it never reverts. A mutant that gives no revertants at all, however many you look for, is a deletion. Second, and this is the property Benzer used, a deletion cannot give a wild-type recombinant with any point mutation whose site lies inside the deleted stretch. To rebuild a whole gene by recombination, each genome must supply the good version of every place the other has lost or broken. If the point mutation's site falls within the region the deletion has removed, the deletion genome has nothing there to give, so no crossover can make a whole copy, and no wild-type plaque appears. If the point mutation's site falls outside the deletion, a crossover can restore the whole gene as before, and wild-type plaques appear.

This gives a fast test of position. Cross a new point mutant against a deletion. Wild-type plaques mean the mutant's site lies outside the deletion; no plaques mean it lies inside. One cross divides the gene into two, inside the deletion or out. Now use not one deletion but a graded set of them, each removing a different stretch, their ends overlapping. The deletions cut the region into a row of small segments. Crossing a new mutant against the set places its site in one segment: the one inside every deletion that gave no plaques and outside every deletion that gave plaques. @fig:g1-07-deletion-map shows the method, after Benzer's map of rII.

::: figure fig:g1-07-deletion-map {fig=g1-07-deletion-map width=1 alt="At the top, a long bar for the rII region, divided by a central line into rIIA on the left and rIIB on the right, with a brace above reading rII. The bar is divided by faint vertical lines into seven numbered segments, 1 to 7 from left to right. Below the bar is a stack of six horizontal bars, the deletions, each spanning a different run of segments: segments 1 to 2, then 1 to 3, then 1 to 5, then 5 to 7, then 6 to 7, then 7 alone. Each deletion bar is drawn under the segments it removes. At the bottom, a short arrow points up to segment 5, labelled a new mutant placed here, with a note: it gives wild-type recombinants with every deletion except the two that remove segment 5. A key reads a mutant inside a deletion gives no wild-type recombinant."}
Deletion mapping of the rII region (redrawn and simplified from Benzer's map, which divided the region into many more segments). A graded set of overlapping deletions cuts rII into numbered segments. To place a new point mutant, cross it against each deletion: it gives wild-type recombinants with the deletions that do not reach its site, and none with those that remove its site. The pattern of plaque and no-plaque pins the mutant to one segment in a handful of crosses, after which fine crosses within the segment give its exact place.
:::

Read the figure as a worked placement. A new mutant is crossed against the six deletions. Suppose it gives wild-type plaques with every deletion that lies wholly on the left and with every deletion that lies wholly on the right, but gives no plaques with the two deletions that reach into the middle. Its site must lie in the stretch that those two middle deletions both remove and the others spare: one segment, found in six crosses rather than hundreds. Once the segment is known, a few fine crosses against the handful of known sites in that segment fix the exact place. Benzer built a reference set of deletions that cut rII into 47 small segments, and used it to sort his thousands of mutants into segments quickly before the fine mapping [@benzer1961].

::: definition def:deletion-mapping (Deletion mapping)
**Deletion mapping** places a point mutation in a gene by crossing it against a set of deletions of known extent. A deletion gives no wild-type recombinant with a point mutation whose site it removes, and gives wild-type recombinants with a mutation whose site lies outside it. A graded set of overlapping deletions cuts the gene into segments, and the pattern of which deletions do and do not recombine with a mutant places its site in one segment, in a few crosses instead of many. Benzer used a set of deletions to divide rII into 47 segments [@benzer1961].
:::

Deletion mapping is quicker than pairwise crossing for the same reason that looking up a word by its first letters is quicker than reading the whole dictionary. Each deletion sorts the mutant to one side of a boundary, and a few well-chosen boundaries narrow it to a small segment at once. The method also keeps the two kinds of mutation at their proper jobs. Deletions, which cannot revert and give sharp all-or-none results, draw the coarse segments; point mutations, which recombine by fine degrees, fill in the order within a segment. Together they gave Benzer the finest map of a gene then made. They also gave the picture of the gene this chapter has reached: one functional cistron, a line of hundreds of sites, mapped coarsely by deletions and finely by recombination.

::: check chk:g1-07-deletion-no-revert
Give two ways a deletion behaves differently from a point mutation. Why does a deletion never revert, and why does it give no wild-type recombinant with a point mutation whose site it removes?
:::

::: check chk:g1-07-place-by-deletion
A new point mutant gives wild-type plaques with four deletions but none with two others, and those two both remove the same middle stretch. Where does the mutant's site lie? Explain how you read the answer.
:::

::: check chk:g1-07-why-faster
Why is deletion mapping faster than crossing a new mutant against every known point mutant in turn? What job do the deletions do, and what job is left to the point mutations?
:::
