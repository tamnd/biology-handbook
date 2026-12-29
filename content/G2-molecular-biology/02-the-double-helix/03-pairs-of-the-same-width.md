---
title: Pairs of the same width
---

On a desk in Cambridge lie four flat shapes cut out of cardboard. It is the end of February 1953. Two of them are large, two are small, and small tongues on their edges stand for the places where a hydrogen can sit. James Watson pushes them about like the pieces of a puzzle. The metal plates for the real model are not ready yet.

You can do the same with two facts that you have now. The backbones are on the outside, at an even distance over the whole length of the molecule. And any order of bases must fit in between.

## Large with small

The [[purine|purines]] A and G have two rings, and the [[pyrimidine|pyrimidines]] C and T have one. Put a base from each chain into the gap, edge to edge, and see how far they reach. Two purines are too wide. Two pyrimidines leave a hole in the middle. A purine with a pyrimidine fills the gap (@fig:g2-02-pairs, below).

::: figure fig:g2-02-pairs {fig=g2-02-pairs width=1 alt="Two base pairs side by side. On the left adenine with two rings faces thymine with one ring, with two hydrogen atoms between them, each followed by a dotted line. On the right guanine faces cytosine with three hydrogen atoms between them. Under each pair an arrow measures 1.04 nanometres between the two sugar atoms. Below stand three pairs of posts at the same distance. A long and a short block fit, two long blocks are too wide, and two short blocks are too narrow."}
Above: pairs 5 and 10 of the crystal 1BNA, laid flat. The grey balls are the first carbon of each sugar. X-rays do not show the hydrogens here, so we set them where the chemistry puts them. Below: the same gap with three pairs of blocks.
:::

This leaves four pairs: A with T, A with C, G with T, and G with C. Now look at the edges.

## A giver meets a taker

A [[hydrogen-bond|hydrogen bond]] needs a group that gives a hydrogen and an atom that takes it. Write the edge of each base from top to bottom, as it stands in @fig:g2-02-pairs:

| Base | First place | Second place | Third place |
| --- | --- | --- | --- |
| A | gives | takes | |
| T | takes | gives | takes |
| G | takes | gives | gives |
| C | gives | takes | takes |

Lay A against T: gives meets takes, and takes meets gives. Two bonds. The third place of T stays empty. Lay G against C: all three places fit. Three bonds. Now try A against C. Gives meets gives at the first place, and two hydrogens push each other away. At the second place takes meets takes, and no hydrogen is there at all. G against T fails in the same way at the first place and the second. So two of the four pairs remain.

::: definition def:g2-02-base-pair (Base pair) {lean="none: a term for two molecules that hold each other"}
A **base pair** is two bases on two chains that lie in one plane and hold each other by hydrogen bonds: A with T, and G with C. Bases that form such a pair are *complementary*. Two chains are complementary if each base of one stands opposite its partner on the other.
:::

You have seen these two pairs in Volumes F2 and F3. New here is the reason for *these* two: one width for all, and a giver for each taker.

::: compare cmp:g2-02-six-ways (Six ways to put two different bases together)
| | Width | First two places | Fits the double helix |
| --- | --- | --- | --- |
| A with T | right | both fit | yes, with two hydrogen bonds |
| G with C | right | both fit, and a third | yes, with three hydrogen bonds |
| A with C | right | both clash | no |
| G with T | right | both clash | no |
| A with G | too wide | not reached | no |
| C with T | too narrow | not reached | no |
:::

In the winter of 1953 the argument had a weak point. Each base can be drawn in two forms, with a hydrogen in one place or in another. In the textbooks of that time G and T stood in the wrong form, with a hydrogen on the oxygen. With these shapes the puzzle does not come out. Jerry Donohue, a chemist who shared the office, said that the other form was far more likely. Watson and Crick thanked Donohue for it in their paper [@watson1953].

## What the pairs explain

Now go back to the clues, one by one.

*The amounts.* If each A on one chain has a T opposite, then the whole molecule holds as many A as T. The same goes for G and C. So Chargaff's rules follow, and nothing was put in to get them.

*The shape.* Both pairs have the same width. More than that: the bonds to the two sugars leave a pair at the same angles, for A-T, T-A, G-C and C-G. So any pair can stand on any step, and the backbone does not notice the difference. This is why one shape serves wheat and herring.

*The freedom.* Along one chain the order is free. "The sequence of bases on a single chain does not appear to be restricted in any way", the paper says [@watson1953].

::: example ex:g2-02-measured-widths (How even is the width?)
For the twelve pairs of the crystal 1BNA the first carbons of the two sugars are apart, in nanometres:

1.071, 1.077, 1.058, 1.035, 1.044, 1.046, 1.023, 1.049, 1.059, 1.044, 1.081, 1.089.

*A-T against G-C.* The four pairs in the middle are A-T or T-A, with a mean of $4.162/4 = 1.041$. The other eight are G-C or C-G, with $8.514/8 = 1.064$. The two differ by about 0.02 nanometres.

*Is that much?* In the same crystal a purine reaches 0.51 nanometres from its sugar carbon to the atom in the middle of the pair, and a pyrimidine only 0.37. So two purines would need 0.14 nanometres more than a right pair. That is six times the difference between the two kinds of right pair.
:::

Do the hydrogen bonds hold the two chains together? Only in part. When the chains come apart, the edges of the bases do not stay empty. They make hydrogen bonds with water instead. What is lost on one side is almost won back on the other. A large share of the hold comes from the *stacking*, the pile of flat rings that water pushes together [@nelson2021]. The hydrogen bonds do something else. A wrong pair has a giver opposite a giver, with no water between to help. So the bonds choose. The stack holds and the edges select.

Watson and Crick saw at once what this could mean. Their paper says: "It has not escaped our notice that the specific pairing we have postulated immediately suggests a possible copying mechanism for the genetic material" [@watson1953]. How cells do it is the matter of Chapter 3, Copying DNA.

::: check chk:g2-02-hypoxanthine
Hypoxanthine is G without its amino group. Its edge reads: takes, gives, and nothing at the third place. With which of the four bases can it pair in a double helix, and with how many hydrogen bonds?
:::

::: check chk:g2-02-if-t-with-t
Somebody proposes a helix in which each base pairs with its own kind, A with A, T with T and so on. Which two clues of this chapter speak against it?
:::
