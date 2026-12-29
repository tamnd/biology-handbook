---
title: A cup of beads
---

A woman carries a small change in the DNA of one chromosome. It lies in a stretch that has no effect that anyone can measure, on her health or on anything else. She has two children. Each child gets one of her two copies of that chromosome, with a chance of one half for each copy. So the chance that neither child has the change is $1/2 \times 1/2 = 1/4$. In one family of four like hers the variant is gone after one generation.

Nothing was wrong with the variant. Nobody lived less long because of it, and nobody had fewer children. Now think of a whole village in which many people carry the variant. In one family it goes to no child, in another to two of two. Do these accidents cancel out? Almost, but not fully. What is left over is the subject of this chapter.

## From people to beads

To see the accidents without the rest of life, we strip the case down. Take a cup with 10 beads. Each bead stands for one copy of a gene. Four beads are red and six are white, for two [[allele|alleles]] of the gene. Neither colour is better. The next generation will have 10 copies too, and each of them is a copy of some bead in the cup. Which bead? You close your eyes and take one. @fig:e1-07-one-generation shows one round.

::: mechanism mech:e1-07-one-generation (How chance moves a share)
1. *The parents.* The cup holds the 10 copies of this generation. Four are red, so the share of red is 0.4.
2. *The draws.* Take a bead without looking, note its colour, put it back and shake the cup. Do this 10 times. Some beads are taken two or three times, and some are never taken.
3. *The young.* The 10 notes are the next generation. In the drawing six of them are red, so the share is now 0.6.
4. *The new cup.* Fill the cup with 6 red and 4 white beads and start again. The next draws begin from 0.6. Nothing pulls the share back to 0.4.

::: figure fig:e1-07-one-generation {fig=e1-07-one-generation width=1 alt="Four panels from left to right. Panel a, the parents: ten beads in a column, four filled ones for red and six hollow ones for white, with the number 4 of 10. Panel b, the draws: the same column with short lines to the right, and beside each bead the number of times it was taken: 2, 0, 3, 1 for the filled beads and 1, 0, 2, 0, 1, 0 for the hollow ones. Panel c, the young: ten beads, six filled and four hollow, with the number 6 of 10. Panel d, the new cup: a cup with six filled and four hollow beads, and the words draw again."}
One generation of a cup with ten beads. Filled beads stand for red ones. No bead is better than another. In (b) chance takes some beads more than once and leaves others out, and in (c) the share has moved from 0.4 to 0.6.
:::
:::

Why do we put each bead back? One copy of a gene can have many descendants. A single parent can leave ten young, and a copy in that parent can be in five of them. If you kept the bead out, each copy could have only one descendant at most.

In a real population the accidents have many causes. One is the lottery of the egg and the sperm, which take one of the two copies that a parent has. Others are a storm, a missed meal or a wave that takes a pup from the beach. They do not ask which variant the animal carries. All of them together have the same effect as your hand in the cup.

A name helps us to say this in few words.

::: definition def:e1-07-neutral-variant (Neutral variant) {lean="none: a term of biology, not a statement of mathematics"}
A **neutral variant** is a variant of a gene whose carriers leave, on average, as many offspring as the carriers of the other variants, in the conditions that we look at.
:::

"On average" matters here. One carrier may leave ten offspring and another none. The variant is neutral if carriers and others have the same [[fitness]]. "In the conditions" matters too. A variant can be neutral in a mild climate and not in a cold one.

The change of a share by the accidents of sampling, from generation to generation, is called [[genetic-drift>]]. *Drift* is the word for a boat without oars: it moves, but it is not going anywhere. Volume E2 has the full theory. Here we need two of its rules, and you can find both with beads.

## The first rule: no direction

You drew 10 beads from a cup with 4 red ones. How many red beads do you expect? The [[expected-number]] is 10 times 0.4, or 4. Sometimes you get 6, sometimes 2. If you did the draw a thousand times from the same cup, the mean would be close to 4. Chance moves the share, but it has no favourite direction.

::: proposition prop:e1-07-mean-share-stays (The expected share stays)
Each of the $N$ copies of a gene in the next generation is drawn at random from the copies of the last generation, and each drawn copy is put back before the next draw. There is no selection, no mutation and no movement from outside. A neutral variant has the share $p$ now. Then its expected share in the next generation is $p$ too.
:::

::: proof
Take one draw. All copies in the cup have the same chance, and a share $p$ of them is of our variant, so this draw gives the variant with chance $p$. The expected number of copies of the variant from one draw is therefore $p$. There are $N$ draws, and expected numbers add up, so the expected number in the next generation is $Np$. Divide by the $N$ copies, and the expected share is $p$.
:::

::: lean prop:e1-07-mean-share-stays
:::

What about a second generation? Whatever share the first one has reached, the expected share of the second is that same share. The mean of all shares that the first can reach is $p$, so the mean for the second is $p$ again. The same step works for each later generation, so the expected share is still $p$ after any number of them.

::: example ex:e1-07-expected-share (Three cups, one mean)
A cup has $N = 10$ copies and the share of red is $p = 0.4$. The expected number of red beads in the next generation is $Np = 10 \times 0.4 = 4$.

Three students draw. They get 6, 3 and 3 red beads. The shares are 0.6, 0.3 and 0.3, and no student has the expected 0.4. The mean of the three shares is $(0.6 + 0.3 + 0.3)/3 = 0.4$. Real draws will not fit so well with only three students. This is an example with made-up draws, chosen so that the mean comes out even.
:::

Read the rule with care. It says "expected". It does not say that the share in *your* cup stays at 0.4. It says that ups and downs balance over many cups. In one cup the share moves in almost every generation, and there is only one cup in a real population.

## How large is the step?

A cup with 10 beads gave a step from 0.4 to 0.6. What about a cup with 1,000 beads? You would expect about 400 red ones, and you might draw 390 or 415. A result of 600 will not happen in your lifetime. The count follows the [[binomial-distribution]], which you met in Volume G1. For our purpose one fact about it is enough: the usual size of the step in the share gets smaller as the number of copies grows. With 100 times as many copies the usual step is 10 times smaller.

| Copies in the cup | Share now | Most draws give a share from | to |
| --- | --- | --- | --- |
| 10 | 0.4 | 0.1 | 0.7 |
| 100 | 0.4 | 0.30 | 0.50 |
| 1,000 | 0.4 | 0.37 | 0.43 |

"Most" means here about 95 to 98 of each 100 draws. The first row says that a cup of 10 can go from four red beads to one in a single generation, with no cause except your hand. In the last row the share hardly moves. So chance is always there, and the size of the population decides how loud it is.

In Chapter 1 a bag served as the control for the hunt for paper moths. The share of light moths in the bag moved up and down without any hunter. You now know what the bag did. The next question is whether living populations do it too, and that needs an experiment in which nobody can say "perhaps one variant was better".

::: check chk:e1-07-put-back
A student draws 10 beads for the next generation but does not put any back. The cup had 10 beads. What is the share of red after this "generation", and why does this not show drift?
:::

::: check chk:e1-07-expected-not-actual
A friend says, "The expected share stays the same, so without selection a population does not change." Where is the mistake? Answer in two or three sentences.
:::

::: check chk:e1-07-neutral-where
A variant changes the colour of the skin of a fish that lives in a cave with no light. Could the variant be neutral there and not neutral in a sunny river? Use the words of @def:e1-07-neutral-variant.
:::
