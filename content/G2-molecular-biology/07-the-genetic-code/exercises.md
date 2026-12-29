---
title: Exercises
---

One star means a short problem, and three stars mean a small project. The wheel of @fig:g2-07-wheel is allowed in all of them.

::: exercise exr:g2-07-translate-by-hand {level=1 kind=context}
A short message is 5'-CCAUGGCUUGUGAAUAGGC-3'.

1. Find the first AUG and translate from there to the stop.
2. Write the coding strand of the DNA, 5' to 3'.
3. Write the other strand of the DNA, also 5' to 3'.
:::

::: exercise exr:g2-07-alphabet-of-three {level=1 kind=computation}
Suppose that RNA had three kinds of base and proteins had 20 kinds of amino acid. How long must a word be at least, and how many words are left over after each of the 21 meanings has one?
:::

::: exercise exr:g2-07-signs-on-a-list {level=1 kind=context}
In a phage gene each plus adds one letter and each minus takes one away. The faults lie close together, and no stop codon stands in the shifted words. Say for each combination whether the gene can work.

1. Plus and minus.
2. Two plus and one minus.
3. Three minus.
4. Four plus and one minus.
5. Two plus and two minus.
:::

::: exercise exr:g2-07-controls-of-poly-u {level=1 kind=context}
Match each worry about the experiment with poly(U) to the tube that answers it: no RNA; single building blocks (UMP, UDP, UTP); poly(A); no ribosomes; an enzyme that cuts DNA.

1. "Any long RNA would do the same."
2. "The counts come from chains that the bacteria had begun."
3. "The clumps have marked phenylalanine that sticks to old protein, and no ribosome is needed."
4. "The sap made the protein from the bacterial genes, and poly(U) only woke it up."
5. "Loose U would have been enough."
:::

::: exercise exr:g2-07-random-copolymer {level=2 kind=computation}
An enzyme joins U and G at random, from a made-up mixture with three U for each G.

1. Calculate the share of each of the eight words.
2. Which amino acids do you expect, and in which amounts, if phenylalanine is set to 100?
3. In 1962 nobody had the wheel. What could be learned from such a result about the word for cysteine, and what could not?
:::

::: exercise exr:g2-07-the-missing-chain {level=2 kind=data}
Two repeats of three letters were tested. (AUC) again and again gave three kinds of chain: isoleucine only, serine only and histidine only. (GUA) again and again gave two kinds: valine only and serine only.

1. Write the three words of each repeat.
2. Give each word of the first repeat its amino acid. Which of your answers needs the wheel?
3. Why did the second repeat give only two kinds of chain?
:::

::: exercise exr:g2-07-the-second-stop {level=2 kind=context}
Mutants of a second kind stop at the same place of alkaline phosphatase. When the enzyme comes back, there are six amino acids at this place: Ser, Tyr, Leu, Glu, Gln and Lys. Tryptophan never comes.

1. Which words are one letter away both from a word for lysine and from a word for tyrosine?
2. Which of them is also one letter away from a word for glutamic acid?
3. Which one is left, and why does the missing tryptophan matter?
:::

::: exercise exr:g2-07-three-frames {level=2 kind=data}
Read the message 5'-AUGCUAAUGACCGUUUAGCA-3' in its three frames. Which frame has no stop? Which one would you choose as the frame of a protein, and why might you be wrong?
:::

::: exercise exr:g2-07-words-of-six {level=3 kind=derivation}
In 1961 the authors wrote that a word has three letters or a multiple of three.

1. Suppose that each fault adds or removes *two* letters and that words have six letters. Work out which of these can grow: plus with minus, plus with plus, three plus. Compare with the results.
2. Give a rule: for which $m$ (letters in each fault) and which $n$ (letters in a word) do three equal faults work, while one and two do not?
3. Which later results in this chapter leave only $n = 3$?
:::

::: exercise exr:g2-07-two-genes-joined {level=3 kind=data}
A certain loss of DNA in phage T4 takes away the end of the piece A of rII, the start of the piece B, and all that stands between them. The joined gene still does the work of B. Now faults are added in the part that is left of A [@crick1961].

- A dye fault, plus or minus, in A: B no longer works.
- A plus and a minus together in A: B works.

1. Explain both results with one ribosome that reads through the joint.
2. What do you predict for a plus in A of a normal phage, in which A and B are not joined?
3. What do you predict for a mutation in the joined gene that makes a UAG in A? And for one that puts Val in the place of Ala in A?
:::

::: exercise exr:g2-07-mean-of-the-wait {level=3 kind=derivation}
A text has $k$ stop words among $N$ possible words. All words are equally probable, and one word says nothing about the next.

1. Show that the probability that the first stop is word number $n$ is $\left(1 - \frac{k}{N}\right)^{n-1} \frac{k}{N}$.
2. Show with the argument of @sec:start-and-stop-words that the mean is $N/k$.
3. The code of ciliates has one stop, and the code of vertebrate mitochondria has four. Calculate both means.
4. In real DNA with many A and T, are stops more frequent or less frequent than 3 in 64? Look at the letters of the three words.
:::

::: exercise exr:g2-07-code-of-a-new-microbe {level=3 kind=context}
A new single-celled organism has been found in a pond, and its genome has been read. When you translate its genes with table 1, most of them break into pieces at UGA.

1. Give three explanations. One of them must have nothing to do with the code.
2. For each explanation, say what you expect to see in the sequences of many genes.
3. Design an experiment on a protein that decides between them. Name the control.
:::

::: exercise exr:g2-07-your-own-record {level=3 kind=data}
Open the record J01415.2 of the human mitochondrial DNA in the European Nucleotide Archive. MT-CO2 begins at base 7,586 and has 684 bases.

1. Translate it with table 1 and with table 2, by hand for the first 20 codons and with an online translation tool or a program of your own for the rest.
2. Count the codons UGA and UGG, and AUA and AUG.
3. Write three sentences for a friend who says that the gene is broken.
:::
