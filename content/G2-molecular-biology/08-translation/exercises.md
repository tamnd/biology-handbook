---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-08-write-anticodons {level=1 kind=context}
After the start codon the message of human beta-globin goes on with 5'-GUG CAU CUG ACU-3'.

1. Write an anticodon with three usual pairs for each codon, from 5' to 3'.
2. Which of the four codons could also be read by an anticodon that begins with G? Write it.
:::

::: exercise exr:g2-08-what-does-it-read {level=1 kind=context}
Which codons does each anticodon read under Crick's rules, and for which amino acids do they stand? The anticodons are written from 5' to 3'.

1. UUU
2. GCC
3. IGC
4. CAU
:::

::: exercise exr:g2-08-order-the-round {level=1 kind=context}
Put these events of one round in order, and say for each whether GTP is split.

- The empty tRNA leaves the E site.
- The chain moves to the amino acid in the A site.
- A loaded tRNA is tested in the A site.
- The ribosome shifts by three bases.
:::

::: exercise exr:g2-08-time-for-titin {level=1 kind=computation}
Titin of human muscle has 34,350 amino acids.

1. How long does one ribosome need at 5.6 amino acids in a second?
2. How long at 17 in a second?
3. The ribosomes stand 100 bases apart. How many are on the message, if all of its codons are in use?
:::

::: exercise exr:g2-08-mistakes {level=1 kind=computation}
Suppose that the ribosomes of a cell make one mistake in 1,000 amino acids. A protein has 300 amino acids.

1. Which share of its chains has no mistake?
2. How many mistakes do you expect in 1,000 chains together?
3. Why is the number of bad chains smaller than your answer to 2?
:::

::: exercise exr:g2-08-read-the-counts {level=2 kind=data}
The table holds the counts of the paper of 1962 [@chapeville1962].

| What the tRNA was and carried | Message | Counts without message | Counts with message |
| --- | --- | --- | --- |
| tRNA for phenylalanine, with phenylalanine | U | 108 | 775 |
| the same, shaken with nickel | U | 111 | 782 |
| tRNA for cysteine, with cysteine | U and G | 162 | 508 |
| tRNA for alanine, with alanine | U and G | 158 | 169 |
| tRNA for cysteine, shaken with nickel | U and G | 67 | 527 |

1. Work out for each row how many times the message raises the counts.
2. Which two rows show that nickel does not harm the RNA?
3. Which row would look different if the ribosome read the amino acid, and what would it show?
:::

::: exercise exr:g2-08-any-load {level=2 kind=context}
You have a tool that puts any amino acid on any tRNA. You also have an extract that makes a known short protein from its message. The protein has glycine in place 12 and nowhere else.

1. Design a test: does the ribosome read the tRNA or its load? Which tRNA do you load with what?
2. Write the result that you expect for each of the two ideas.
3. Name two controls and say what each of them would catch.
:::

::: exercise exr:g2-08-twenty-two {level=2 kind=derivation}
In your mitochondria a tRNA with U in the first place of the anticodon reads all four codons of a group, when they have one meaning. The mitochondrial code has eight such groups. Its other 28 codons for amino acids form 14 groups of two.

1. Show that 22 tRNAs are enough.
2. How many codons are left over from the 64, and what do they do?
3. Why can such a tRNA not be used for the codons of histidine and glutamine, CAU, CAC, CAA and CAG?
:::

::: exercise exr:g2-08-two-choices {level=2 kind=computation}
A ribosome is offered 900 right and 900 wrong tRNAs. In the first test 1 wrong one in 30 passes and all the right ones. Each tRNA that passes costs one GTP. In the second test 1 wrong one in 30 passes again, and 95 right ones in 100. These are made-up numbers.

1. How many right and how many wrong amino acids go into chains?
2. What is the share of mistakes? What would it be with the first test only?
3. How many GTP are split for each amino acid that goes in?
:::

::: exercise exr:g2-08-strings-of-ribosomes {level=2 kind=data}
An extract of young red cells was spun through sugar solution. The numbers are made up, close to real ones. The label is an amino acid that had been in the cells for one minute.

| Ribosomes on a string | Share of all ribosomes (%) | Label (counts) |
| --- | --- | --- |
| 1 | 10 | 50 |
| 2 | 5 | 90 |
| 3 | 10 | 270 |
| 4 | 20 | 730 |
| 5 | 40 | 1,850 |
| 6 | 15 | 830 |

1. Work out the counts for each percent of ribosomes. What is odd about the first row?
2. Which string is the most common one, counted as *messages* and not as ribosomes? Leave the single ones out.
3. Draw the table that you expect when a little RNA-cutting enzyme was added first.
:::

::: exercise exr:g2-08-find-the-stem {level=2 kind=data}
Four made-up RNAs do the same work in four bacteria. They are written from 5' to 3', with a space after each stretch.

- A: GCAU UUCAA AUGC
- B: GGAU UACGA AUCC
- C: CCGU UUGAA ACGG
- D: GCGU UUCGA ACGC

1. Which places pair with which? Number the places from 1 to 13.
2. For which of the pairs do the four sequences give evidence, because both letters change together?
3. A friend says that the pair of places 4 and 10 is proved best of all, because it never changes. What do you answer?
:::

::: exercise exr:g2-08-enough-ribosomes {level=2 kind=estimation}
A cell of *E. coli* has about 3 million protein molecules, with about 300 amino acids each. Before it divides, it must make them all once more.

1. How long do 30,000 ribosomes need for this at 17 amino acids in a second?
2. How many ribosomes does it need to be ready in 20 minutes?
3. Compare with the range of ribosomes for one cell in @sec:translation-across-scales.
:::

::: exercise exr:g2-08-a-new-letter {level=3 kind=context}
Somebody wants *E. coli* to put a 21st amino acid at one chosen place of one harmless protein. The codon UAG is to call for it. Plan on paper which molecules the cell must have in addition.

1. Which tRNA is needed? Write its anticodon.
2. What must the new synthetase do, and what must it never do? List the four combinations of old and new tRNA with old and new amino acids.
3. Which molecule of the cell competes for UAG, and what comes out when it wins?
:::

::: exercise exr:g2-08-model-of-a-pulse {level=3 kind=derivation}
A chain is made at an even speed from the N-terminus, in the time $T$. Label is given for the time $\tau$, shorter than $T$. Look only at the chains that are finished in this time. Let $x$ be the place along the chain, from 0 at the N-terminus to 1 at the C-terminus.

1. A chain is finished at the time $t$ after the label came. From which place $x$ on is it labelled?
2. Show that the share of finished chains with label at the place $x$ is $1-(1-x)T/\tau$, and 0 where this is negative.
3. Draw the curve for $\tau = T/2$ and for $\tau = T/4$. Compare with @fig:g2-08-dintzis.
4. What does the curve become when the label stays for a time much longer than $T$?
:::

::: exercise exr:g2-08-fold-a-trna {level=3 kind=data}
This is the tRNA for glutamine of *E. coli*, as read in the entry 1GTR [@rould1991]. The first letter is missing in the crystal, so the row begins with letter 2. It is written from 5' to 3' without marks for changed letters.

GGGGUAUCGCCAAGCGGUAAGGCACCGGAUUCUGAUUCCGGCAUUCCGAGGUUCGAAUCCUCGUACCCCAGCCA

1. Copy it on squared paper. Find the 3' end and the four letters that stay free.
2. Find the stem that joins the two ends, then the lower stem, then the other two.
3. Mark the anticodon. Which codons does it read?
4. In one stem two letters face each other that cannot pair. Which?
:::
