---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:g2-15-translate-twice {level=1 kind=computation}
A made-up message reads AUG CUG UGG UGA GAG AGG UAA.

1. Translate it with the standard code.
2. Translate it with the code of the mitochondria of vertebrates, where UGA is tryptophan, AUA is methionine, and AGA and AGG stop.
3. Translate it with the code of *Candida albicans*, where CUG is serine.
:::

::: exercise exr:g2-15-count-the-changes {level=1 kind=data}
Use @fig:g2-15-code-changes.

1. How many codons have changed in exactly one table?
2. Four codons that begin with CU have changed. In one of the tables all four changed together. What do they mean there?
3. Which amino acid has the most codons that have changed somewhere?
:::

::: exercise exr:g2-15-cut-and-compare {level=1 kind=computation}
Here are three made-up pieces of RNA.

- A: AACUCGUACACACCGAAUUCUGCCUAAGUCAUCCGA
- B: AACUCGUACAUACCGAAUUCUGCCUAAGUCAUCCGA
- C: AACUUGUACAUACCGAAGUCUGCCUAAGUUAUCCGA

1. Cut each after every G, and list the words of six or more letters. Leave out the last piece if it does not end in G.
2. Work out $S$ for the three pairs.
3. A and B differ in one letter. Why is $S$ not close to 1?
:::

::: exercise exr:g2-15-too-large-too-small {level=1 kind=context}
Each sentence says too much. Write it again so that it says what was shown.

1. "The genetic code is the same in all living things."
2. "Woese and Fox proved that archaea and eukaryotes are sister groups."
3. "Crick showed that a change in the code is impossible."
4. "The last universal common ancestor had 355 genes."
:::

::: exercise exr:g2-15-five-microbes {level=1 kind=data}
Five unknown ribosomes were compared with three of the table. The shares are made up.

| Unknown | with yeast | with *Escherichia coli* | with *Methanosarcina barkeri* |
| --- | --- | --- | --- |
| P | 0.07 | 0.23 | 0.09 |
| Q | 0.31 | 0.06 | 0.08 |
| R | 0.09 | 0.11 | 0.29 |
| T | 0.08 | 0.21 | 0.10 |
| U | 0.02 | 0.03 | 0.02 |

1. Sort P, Q, R and T into the three groups.
2. T was taken from the leaf of a bean. What could it be?
3. What do you say about U?
:::

::: exercise exr:g2-15-word-survives {level=2 kind=derivation}
Two RNAs descend from one. Each letter of the pair differs with the chance $p$, and the letters do not affect each other.

1. Show that a word of $n$ letters in one catalogue is also found at the same place in the other with the chance $(1-p)^{n+1}$. Why is it $n + 1$ and not $n$?
2. Work out this chance for $n = 7$ and $p = 0.02$, $0.10$ and $0.25$.
3. Explain with these numbers why the measure $S$ is good for close relatives and poor for distant ones.
:::

::: exercise exr:g2-15-row-of-zeros {level=2 kind=data}
When we made the table of @sec:three-branches-from-one-molecule from sequences of today, our first try gave a strange row. *Corynebacterium diphtheriae* shared between 0.00 and 0.036 with each of the twelve others. In the table of 1977 it shares 0.34 with the *Bacillus*.

1. Which value did shuffled sequences give? What does the row tell you, then?
2. The sequence had been cut out of a whole genome by its place numbers. Name a mistake that would give a real sequence and still such a row.
3. How would you test your idea in one minute?
4. Why was it good to have the old table at hand?
:::

::: exercise exr:g2-15-twelve-places {level=2 kind=estimation}
In a small mitochondrial genome a codon occurs at 12 places. In a bacterial genome the same codon occurs at 12,000 places. The numbers are made up. Assume that a new meaning is harmless at each place with the chance 0.8.

1. What is the chance that all 12 places stand the change?
2. Give the chance for the bacterium as a power of ten.
3. Compare the two, and say what this has to do with the list of known tables.
:::

::: exercise exr:g2-15-globin-in-other-cells {level=2 kind=context}
The message of human beta-globin holds 15 codons CUG, three codons AGG for the arginines 31, 41 and 105, and no AUA and no UGA. What would come out if it were translated

1. in the egg cell of a frog;
2. in *Candida albicans*, where CUG is serine;
3. in a human mitochondrion, where AGG is a stop?

For 2 and 3 say also whether the chain could still work.
:::

::: exercise exr:g2-15-places-left {level=2 kind=computation}
The beta-globins of chimpanzee, gorilla, rabbit, mouse, echidna, chicken and frog differ from the human chain at 0, 1, 14, 29, 31, 45 and 80 of 147 places.

1. Suppose that the changes of each animal fell on random places, and that the animals did not affect each other. What is the chance that a given place escapes all seven?
2. How many places should be the same in all eight chains?
3. The true number is 52. Give two reasons why it is larger. One of them has nothing to do with the work of the protein.
:::

::: exercise exr:g2-15-was-it-there {level=2 kind=context}
Did the last universal common ancestor have it? Answer "yes, well supported", "open" or "no reason to think so", with one sentence for each.

1. Transfer RNA.
2. A nucleus.
3. A gene that is found in all eukaryotes and in no bacterium or archaeon.
4. A gene in most bacteria and most archaea, whose tree has one old fork between the two.
5. A membrane of the lipids that bacteria have today.
:::

::: exercise exr:g2-15-mud-from-a-pond {level=2 kind=context}
In the mud of a pond you find a new microbe that grows without air. You want to know whether it is a bacterium or an archaeon. A recognised laboratory will do the work for you. Write the plan.

1. Which molecule do you ask for, and with what do you compare it?
2. Which two controls do you ask for? Think of the tube, and of other cells in the mud.
3. The answer comes back: it is like *Escherichia coli* in the ribosomal RNA, and its wall has no peptidoglycan. What do you conclude?
:::

::: exercise exr:g2-15-gene-from-end-to-end {level=2 kind=computation}
A made-up gene has three exons of 200, 150 and 400 bases and two introns of 300 and 900 bases. The start codon begins at place 81 of the message. The stop codon ends at place 530 of the message.

1. How long is the gene, and how long is the message without its tail?
2. How many residues has the chain that the ribosome makes?
3. In which exon lies the stop codon?
4. A mutation removes one base from exon 2. Which steps of @mech:g2-15-end-to-end go on as before, and which one goes wrong?
:::

::: exercise exr:g2-15-own-catalogue {level=3 kind=data}
Write a program, in a language of your choice, that does the work of @lab:g2-15-table-again for all thirteen sequences.

1. Make the table of 78 values. Compare it with `sab-1977.csv`: draw a chart with the old value across and the new value up.
2. Change the rule. Count words of four or more letters, and then only words of nine or more. What happens to the values inside and outside the blocks?
3. Add an RNA of your own choice from a public database, and predict its group before you run the program.
4. Shuffle the letters of the sequences ten times and give the average share by chance for each of your three rules.
:::

::: exercise exr:g2-15-letter-of-1978 {level=3 kind=context}
The year is 1978. You have studied bacteria for thirty years and find the paper of Woese and Fox hard to swallow.

1. Write a letter of at most 150 words with your best objection. It must fit all the numbers of the table.
2. Name one observation that would convince you, and one that would sink the claim.
3. Answer the letter in at most 150 words, with facts from this chapter that were known by the end of 1977.
:::

::: exercise exr:g2-15-walk-another-gene {level=3 kind=data}
Do with another gene what @sec:one-gene-from-end-to-end does with beta-globin. Insulin (*INS*) or lysozyme (*LYZ*) are good choices.

1. Find the gene in Ensembl. Write down its length, its exons and introns, and the length of the coding part. Do the numbers fit together?
2. Find the protein in UniProt. Which residues are cut off before the protein is finished?
3. Take the same protein from five other animals and count the differences. Choose the animals before you look.
4. Mark the places that are the same in all six, and look up which of them do the work.
5. Write one page: what does the gene fix, and what have its relatives taught you?
:::
