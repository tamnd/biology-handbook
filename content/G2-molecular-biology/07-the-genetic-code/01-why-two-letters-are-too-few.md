---
title: Why two letters are too few
---

Here is the start of the translated part of a human gene, beta-globin, as it stands on the coding strand. Below it is the start of the protein that it spells [@ensembl2026].

| Molecule | Direction | Order |
| --- | --- | --- |
| coding strand of DNA | 5' to 3' | ATGGTGCATCTGACTCCTGAGGAGAAGTCT |
| protein | amino end to carboxyl end | Met Val His Leu Thr Pro Glu Glu Lys Ser |

There are thirty bases and ten amino acids. With both rows on the table, a schoolchild can say it: three for one.

Around 1960 nobody had both rows for any gene. Proteins could be read, as you saw with insulin in Volume M1. Genes could not. So people did what you can do too with a pencil: they asked which rules are *possible* at all.

## A count of possible words

The start of the problem is this. A gene is a row of bases, and there are four kinds. A protein is a row of amino acids, and cells put twenty kinds into the chain. The order of the first fixes the order of the second (Chapter 4, Genes and proteins). The rule that ties them is the [[genetic-code>]].

One base cannot stand for one amino acid, because four kinds of sign cannot name twenty things. So several bases together must make a word. How many?

::: proposition prop:g2-07-two-is-too-few (Two letters are too few, and three are enough)
Let a word be a row of $n$ bases, each one of four kinds, and let each word have one meaning. For 20 amino acids and one sign for the end of the chain, 21 different meanings are needed. Words of two bases give 16 words, and that is too few. Words of three bases give 64 words, and that is enough.
:::

::: proof
*The count of words.* The first base can be any of four. For each of these four, the second base can be any of four. So there are $4 \times 4 = 16$ words of two bases. For each of the 16, the third base can be any of four, and this gives $16 \times 4 = 64$ words of three.

*Two is too few.* Each word has one meaning. So 16 words have at most 16 different meanings. But 21 are needed, and $16 < 21$. At least five meanings would have no word.

*Three is enough.* Since $64 \ge 21$, we can give each of the 21 meanings a word of its own, and 43 words are left over.
:::

A computer program for proofs can check this count to its last step. It checks the counting and not the chemistry. That there are twenty amino acids, and that a word has one meaning, are facts about living things. Experiments must show them.

The count does *not* say that the word has three letters. Four would do, and so would seven. It says that the word has *at least* three. And it leaves 43 words over, with no hint of what they do. Keep that number in mind.

## Can one letter belong to three words?

There is a second question before we can cut a message into words. Do the words stand side by side, or do they lie over each other like tiles on a roof?

Take the first nine letters of the beta-globin message, 5'-AUGGUGCAU-3'. Side by side they give three words: AUG, GUG, CAU. If the words overlap as much as they can, a new word starts at each letter: AUG, UGG, GGU, GUG, UGC, GCA, CAU. In the 1950s some people liked the idea, for it would save much room.

Overlap has a price. Two overlapping words that follow each other use only four letters together. So there are $4^4 = 256$ possible pairs of words. But two neighbours in a protein can be any of $20 \times 20 = 400$ pairs. In such a code at least 144 of the 400 pairs could never be found in any protein. In 1957 Sydney Brenner compared this kind of count with the sequences that were known by then. No code in which each letter belongs to three words could make them [@brenner1957].

The second reason came from mutants. When each letter belongs to three words, one changed letter changes up to three amino acids side by side. Tobacco mosaic virus was treated with a substance that changes single bases of its RNA. In the protein of the mutants one amino acid was usually changed, and its neighbours were not [@tsugita1960; @crick1961].

So the words stand side by side. The letter at one place belongs to one word.

::: check chk:g2-07-overlapping-change
The fifth letter of 5'-AUGGUGCAU-3' changes from U to C. Which words change if they stand side by side? Which change if a new word starts at each letter?
:::

## What a word is in molecules

A gene has *words*, a message is *read*, there is a *code*: these are figures of speech. No one reads, and a base means nothing. Here is what happens.

A ribosome holds a [[messenger-rna]], a strand of RNA with a copy of the gene. Three neighbouring bases of it lie free in a groove of the ribosome. Small RNA molecules drift in and out of this groove. Each of them carries one amino acid at its far end, and it has three bases of its own at the near end. When its three bases pair with the three of the message, it stays long enough, and its amino acid is joined to the chain. Then the ribosome moves on by three bases. The small RNA is a [[transfer-rna>]], and Chapter 8, Translation, is about it and its machine.

Now we can give the word its name.

::: definition def:g2-07-codon (Codon) {lean="none: a term of molecular biology"}
A **codon** is a row of three neighbouring bases of a messenger RNA that the ribosome takes as one unit. It calls for one amino acid, or it ends the chain. It is written from its 5' base to its 3' base.
:::

The direction matters. 5'-UUG-3' and 5'-GUU-3' have the same three bases, and they call for two different amino acids. If you find a codon printed with no marks, its 5' end is at the left.

A codon belongs to the message, so it is written with U. In tables of genes you find the same words with T, as in the first table of this section. That is the coding strand of the DNA, which has the same order as the message.

We have used the number three in a definition, and we have not yet shown it. Three is the shortest word that can do the work, and a cell has never promised to use the shortest. The next section shows how people found out.
