---
title: Three ways to copy a helix
---

In the evening one cell of *E. coli* falls into a bottle of warm broth. It divides every half hour. After ten hours, that is after 20 rounds, there are $2^{20} = 1048576$ cells, and the broth is getting cloudy. Take any two of the million cells and compare their DNA. Letter for letter it is the same, but for a rare slip. No cell had a list to copy from except its own DNA. So the DNA must hold what is needed to make more of it.

## Each strand is a mould

You know from Chapter 2, The double helix, that A stands opposite T and G opposite C. So if you know one strand, you know the other. Cover the lower line with your hand and write it yourself:

| | |
| --- | --- |
| strand 1 | 5'-A T G G T G C A T-3' |
| strand 2 | 3'-T A C C A C G T A-5' |

This is how a mould works. A mould and the cake that comes out of it are not the same, yet each fixes the shape of the other. James Watson and Francis Crick said so in the spring of 1953, in their second paper on DNA [@watsoncrick1953b]. Let the two strands part, they wrote, and let each of them gather new partners along its length.

A strand that is read to make its partner is called a *template*. A template is not used up. After the copy it is still there, with all its letters.

## Not everyone believed it

The idea was good, and there was a serious objection. The two strands do not lie side by side like the rails of a track. They are wound round each other, once in about 10.5 pairs. To pull them apart you must unwind each turn.

::: example ex:g2-03-turns (How many turns?)
The ring of *E. coli* K-12 has 4,639,221 pairs [@blattner1997]. The two strands are wound round each other
$$ \frac{4639221}{10.5} = 442000 $$
times. All of these turns must be gone when two rings part.

Forty minutes are 2,400 seconds, so on average $442000/2400 = 184$ turns are undone in each second. Two places share the work, as you will see in @sec:where-copying-begins, and at each of them the DNA turns about 92 times in a second. That is faster than the wheel of a racing car.
:::

In 1954 Max Delbrück found this hard to believe [@delbruck1954]. Delbrück proposed another way. Cut the strands every few turns, join new parts to old ones across the cut, and nothing needs to be unwound over a long distance. After such a copy each strand would be a patchwork of old and new.

There is a third way. Perhaps the old helix stays whole and only serves as a model, as a statue does for a painter. Then both strands of the new helix are new.

## Three models, side by side

Give the three ways their names. They say what becomes of the *old* material.

::: definition def:g2-03-semiconservative (Semiconservative replication) {lean="none: a statement about which molecules hold old material, tested by experiment"}
In **semiconservative replication** the two strands of a DNA helix part, and each one gets a new partner. So each daughter helix has one old strand and one new strand.
:::

The word means "half kept". In the *conservative* model the old helix is kept whole, with both of its strands. In the *dispersive* model the old material is scattered over all strands in short parts. @fig:g2-03-three-models follows each model through two rounds.

::: figure fig:g2-03-three-models {fig=g2-03-three-models width=1 alt="Three rows, one for each model. Each shows one old double helix, two helices after one copy, four after two copies, and the predicted bands on a scale from light to heavy. Semiconservative: half-old helices and one middle band, then two half-old and two new helices with a middle and a light band. Conservative: the old helix stays whole, with a heavy and a light band both times. Dispersive: every strand is a mixture, with one middle band and then one band between middle and light."}
Three models for two rounds of copying. Old strands are blue, new ones red. On the right are the bands that each model predicts when DNA is sorted by its density, after one and after two rounds.
:::

Now suppose that you can sort DNA by weight, and that old DNA is heavy and new DNA is light. Then the models disagree, and you can say where.

::: compare cmp:g2-03-predictions (What the models predict)
| | Semiconservative | Conservative | Dispersive |
| --- | --- | --- | --- |
| After one round | all DNA half heavy | half of it heavy, half light | all DNA half heavy |
| After two rounds | half of it half heavy, half light | a quarter heavy, three quarters light | all DNA a quarter heavy |
| After many rounds | two molecules stay half heavy | one molecule stays heavy | all DNA close to light |
| If the strands are parted after one round | one heavy strand, one light strand | strands of a helix are alike | all strands half heavy |
:::

After one round the first and the third model say the same. So one round is not enough. You need the second round, or you must part the strands. A good experiment measures where the rivals disagree.

## Counting old strands

The first model makes an exact claim about numbers. You can prove it without a tube.

::: proposition prop:g2-03-two-old-strands (Two molecules keep the old strands)
Start with one double helix and copy it for $n$ rounds in the semiconservative way, with $n \ge 1$. No molecule is lost, and each strand is copied once in each round. Then there are $2^n$ molecules, and exactly two of them hold a strand of the first helix.
:::

::: proof
*The number of molecules.* In a round each molecule gives two. One molecule becomes $2$, then $4$, and after $n$ rounds $2^n$.

*The old strands.* The first helix has two strands. Copying breaks no strand and joins none to another, so after any number of rounds there are two old strands, neither more nor fewer. All other strands were made later and are new.

*They are in two different molecules.* In the first round the two old strands part, and each gets a new partner. So after round 1 no molecule holds both. In each later round an old strand parts from its partner and gets a newly made partner. So the two old strands never meet again, and exactly two molecules hold an old strand.
:::

The proof counts strands, and a computer program for proofs can check it. It says nothing about chemistry. It says what follows *if* cells copy in this way. Whether they do is a question for an experiment and not for a proof.

::: example ex:g2-03-ten-rounds (After ten rounds)
After 10 rounds there are $2^{10} = 1024$ molecules. Two of them hold an old strand. Their share is $2/1024 = 0.00195$, about 2 in 1,000.

The other 1,022 molecules are new in both strands. And what about the *letters*? They are the same in all 1,024. The old material is thinned out from round to round, and the message is not.
:::

::: check chk:g2-03-four-rounds
A helix is copied four times in the semiconservative way. How many molecules are there, how many of them hold an old strand, and how many single strands are new?
:::

::: check chk:g2-03-conservative-count
Do the same count for the conservative model: how many molecules hold old material after four rounds, and how many old strands does each of them hold?
:::
