---
title: Why the code is hard to change
---

Read the human beta-globin chain from its first residue to its last, and put a mark at each leucine. There are 18. Now look into the message to see which codons call for them. Three are CUC, and 15 are CUG. No other codon occurs so often in this message.

Keep those 15 in mind. They show the difference between a change in a gene and a change in the code.

## One place or all places

A [[mutation>|mutation]] in the globin gene changes one codon at one place. The sickle cell change is of this kind: one base, one amino acid, in one of the many proteins of the body. Chapter 9, Mutation in molecules, was full of such cases.

A mutation in the gene of a transfer RNA is another matter. Suppose that the transfer RNA for CUG were from now on loaded with serine. Each CUG in the cell would then call for serine. In beta-globin that hits 15 places at one stroke, as @fig:g2-15-one-word-changed shows. And it hits each other protein of the cell too, on the same day.

::: figure fig:g2-15-one-word-changed {fig=g2-15-one-word-changed width=1 alt="Two rows, each with the chain of beta-globin drawn as a winding string of 147 beads. Upper row, a change in one gene: one bead is marked, place 7. Lower row, a change in one transfer RNA: fifteen beads are marked, at the places 4, 15, 29, 32, 33, 49, 76, 79, 89, 92, 97, 107, 111, 115 and 142. Beside each row stands a small picture: a gene with one changed letter, and a transfer RNA with another amino acid at its upper end."}
A change in the gene hits one place of one protein. A change in a transfer RNA hits each place with that codon, here the 15 leucines written CUG, and in all proteins of the cell. The first methionine is counted. Data set `beta-globin` [@ensembl2026].
:::

::: example ex:g2-15-all-fine (Fifteen places that must all stand it)
Suppose each of the 15 places could take serine in place of leucine with a chance of 9 in 10, and that the places do not affect each other. Both are invented for this example, and the first is generous. What is the chance that the chain still works?

All 15 must be fine, so $0.9^{15} = 0.206$: about one in five.

Now take a cell in which 1,000 kinds of protein matter as much, each with 15 such codons. All 15,000 places must be fine. The logarithm of $0.9$ is $-0.0458$, and $15000 \times (-0.0458) = -687$. So the chance is about $10^{-687}$.

The exact exponent means nothing, since the 9 in 10 was invented. The point is the way the chances multiply. A change that is mild at each place is ruinous when it comes to all places at once.
:::

In 1968 Francis Crick drew the conclusion. Once a cell has many proteins that work, he wrote, any change of the code "would be lethal", or nearly so [@crick1968]. So the code stays as it is, whatever it was like when it became fixed. The idea has kept its name from that paper, the *frozen accident*.

## How it changed all the same

And yet there are those 26 other tables. How did any line of cells get across? Look again at which codons changed. A codon hurts less if it is rare, and the fewer proteins there are, the fewer places are hit. Two ways across have been proposed, and they do not exclude each other.

*First empty the word, then give it away.* Many genomes slowly drift towards more A and T, or towards more G and C. In such a drift one codon after another gives way to a neighbour that means the same, until the rarest has gone from the genome. Then its transfer RNA can be lost without harm. If the codon comes back later, by new mutations, another transfer RNA may read it, and it has a new meaning. No protein is harmed on the way. Syozo Osawa and Thomas Jukes called this *codon capture* [@osawa1989].

*Read one word in two ways for a time.* A transfer RNA can appear that also fits a codon that already has a meaning. For a time each such place gets one amino acid in some chains and another in the rest. If the cells stand this, the new meaning can win in the end. The yeast *Candida albicans* shows that a cell can live with two meanings. There CUG stands for serine. Its odd transfer RNA carries serine, but it has traits of a transfer RNA for leucine as well [@santos1996], and now and then leucine still gets in.

Both ways are easier for a small genome. This fits what the list shows: most of the changes are in mitochondria, whose DNA has few genes left, and in bacteria with small genomes [@koonin2017]. The three stops fit too. A stop occurs once in a gene, at its end, and a leucine codon can occur 15 times.

## A test in the laboratory

Is it true that an emptied word is free? Then one should be able to do on purpose what the first idea says happens by drift. Two groups have done it with harmless laboratory strains of *Escherichia coli*.

::: evidence ev:g2-15-emptied-word (Can a cell do without a word of the code?)
*Question.* Can a bacterium live when a codon has been taken out of its whole genome?

*Method.* In 2013 one group changed each of the 321 known UAG stops of an *Escherichia coli* to UAA. Then it deleted the protein that ends chains at UAG [@lajoie2013]. In 2019 another group replaced the whole genome by a made one of about 4 million base pairs. In it two codons for serine, and UAG, had been swapped for words with the same meaning, at more than 18,000 places [@fredens2019].

*Control.* The parent strain grows beside the changed one in the same broth.

*Result.* Both strains live. The first takes about 60 percent longer to double than its parent. The second needs 90 minutes where its parent needs 58. In the second a transfer RNA for serine that all *Escherichia coli* need could be removed, because its codons had gone.

*Rules out.* That the 64 words are all needed for life, and that a cell dies when its use of the code is changed step by step.

*Open.* How long such a change takes in nature, and which of the two ways each line on the list went.
:::

Look at the order of the steps. The word was emptied first, and the reader of the word was taken away afterwards. The other order would have been the mass accident of our example.

## Was it pure chance?

Crick's idea explains why the code stays. It says nothing about why it is this one. On that question three ideas are on the table.

::: compare cmp:g2-15-why-this-code (Three ideas about why the code is as it is)
| | A frozen accident | A table that softens errors | A fit between word and amino acid |
| --- | --- | --- | --- |
| What it says | the first table that worked was kept | among early tables, those in which a mistake does little harm did better | some amino acids stick to their own codons or anticodons |
| What speaks for it | known chemistry forces no table | neighbours in the table are often alike; in one count only about one random table in a million was better [@freeland1998] | some RNAs selected in the laboratory bind an amino acid near such triplets |
| What speaks against it | the table has more order than a throw of dice | far better tables could exist, "billions of variants" [@koonin2017] | the finding holds for a few amino acids at most |
:::

These ideas can be true together, each for a part of the table. No fossil of an early code exists, so the question is open, and perhaps it will stay so.

::: pitfall pit:g2-15-frozen-is-not-perfect (Frozen is not the same as perfect)
That a thing never changes does not show that it is the best possible. Railway tracks keep their width because all the trains fit them. The code is kept because all the genes are written in it.
:::

::: check chk:g2-15-wrong-order
A student repeats the work of 2013, but deletes the protein that reads UAG first and changes the 321 stops later. What happens to the cells, and why?
:::
