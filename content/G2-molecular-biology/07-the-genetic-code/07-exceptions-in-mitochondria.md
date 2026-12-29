---
title: Another code in your mitochondria
---

Take a human gene from a mitochondrion. It spells one part of the enzyme that hands electrons to oxygen, and its name is MT-CO2. Put its 684 letters into a computer program that knows the wheel of @sec:the-rest-of-the-sixty-four. The program writes 64 amino acids, meets UGA, and stops. The true protein has 227.

Is the program broken? No. It used the wrong table.

## What the beef heart said

Your [[mitochondrion]] has its own small DNA (Volume C1), and its own ribosomes. In 1979 Bart Barrell, Alan Bankier and Jacques Drouin had read this gene from human mitochondria. The amino acids of the same protein were known from beef heart, where it is easy to get in quantity [@barrell1979]. They laid the two side by side.

The two agreed at most places, as you would expect for two mammals. But in the middle of the human gene stood UGA. In the beef protein the matching place had tryptophan, and the chain went on.

::: evidence ev:g2-07-human-mitochondria (Has UGA another meaning in human mitochondria?)
*Question.* Does UGA end a chain in human mitochondria, as it does elsewhere?

*Method.* The order of bases in the human gene was laid beside the order of amino acids in the beef protein, codon by codon [@barrell1979].

*Control.* The rest of the gene is the control. If the sequence of the DNA had a mistake that shifts the frame, the two rows would differ from there on. They went on in step.

*Result.* Where the human gene has UGA, the beef protein has tryptophan. In the same way AUA seemed to stand for methionine and not for isoleucine.

*Rules out.* That the code is the same in each place where proteins are made.

*Open.* The protein was from cattle and the gene from people. Later work on many species gave the table that is used now.
:::

You can repeat it today. In the record of the human mitochondrial DNA, MT-CO2 has UGA at the codons 65, 106 and 163 [@enahumanmito]. It has eight codons AUA. Read with the wheel it falls into pieces. Read with the other table it gives one chain of 227 amino acids, and then comes UAG, a stop in both codes.

## The published list

The variants of the code are collected in one list, with a number for each. Andrzej Elzanowski and Jim Ostell keep it. This book uses version 4.5 [@ncbicodes2026], in the copy that comes with Biopython, a set of free programs for biologists [@cock2009]. Number 1 is the standard code. Here are five others and the words in which they differ from it.

| Number and name in the list | UGA | AUA | AGA and AGG | Other words |
| --- | --- | --- | --- | --- |
| 1, standard | stop | Ile | Arg | (the wheel) |
| 2, mitochondria of vertebrates | Trp | Met | stop | none |
| 3, mitochondria of yeast | Trp | Met | Arg | CUU, CUC, CUA and CUG are Thr |
| 4, mitochondria of moulds, and *Mycoplasma* | Trp | Ile | Arg | none |
| 5, mitochondria of invertebrates | Trp | Met | Ser | none |
| 6, nuclei of ciliates | stop | Ile | Arg | UAA and UAG are Gln |

Rows 4 and 6 show that not only mitochondria have other codes. In *Mycoplasma*, bacteria without a wall, UGA is tryptophan [@yamao1985]. In ciliates, single cells with rows of fine hairs, two of the stop words call for glutamine, and this is in the nucleus. It was found in *Tetrahymena*, a ciliate of ponds [@horowitz1985]. A search in more than 250,000 genomes of bacteria and archaea found five new changes, and the authors count more than 30 lines of life in which the code changed [@shulgina2021].

The changes are small: about sixty words are the same in each table. A code that had begun anew would look like another shuffle of the cards. These are copies of one old table with small changes. Chapter 15, Molecules and evolution, asks why the table is so hard to change, and how it could change at all.

::: compare cmp:g2-07-two-codes-in-a-cell (Two codes in one human cell)
| | Messages from the nucleus | Messages made in mitochondria |
| --- | --- | --- |
| Where are they translated? | on ribosomes in the cytosol | on ribosomes inside the mitochondrion |
| How many words for an amino acid? | 61 | 60 |
| Which words stop? | UAA, UAG, UGA | UAA, UAG, AGA, AGG in the list |
| Codons ending in A or G with the same meaning | 14 pairs of 16 | 16 pairs of 16 |
:::

Look at the last row. The two exceptions of the standard code are gone in your mitochondria. Theirs is the more regular code of the two.

## What is still open

The list has AGA and AGG as stops in the mitochondria of vertebrates. In people only one gene ends with each of them. MT-CO1 ends with AGA. How does the ribosome stop there? The message ends with 5'-AAA UCU AGA-3' [@enahumanmito]. In 2010 a group found that the ribosome slips back by one base, and then it meets UAG, an ordinary stop [@temperley2010]. In 2023 another group showed with pictures of the ribosome that a protein binds to the codon itself and ends the chain [@saurer2023]. Both cannot be the whole story.

## A twenty-first amino acid

In about 25 genes of your own cells a UGA *inside* the message calls for the amino acid selenocysteine, which has selenium in the place of sulfur [@kryukov2003]. In all other genes UGA is a stop. The message itself makes the difference. Behind the coding part it folds into a special shape, and proteins that bind to it help the right transfer RNA to the ribosome [@alberts2023].

So "one word, one meaning" was a good assumption for the count in @sec:why-two-letters-are-too-few, and it is not a law of nature.

::: check chk:g2-07-which-table
The message 5'-AUG AUA UGA CUA AGA-3' is read (a) in the cytosol of a human cell, (b) in a human mitochondrion, (c) in the mitochondrion of a fly. Which chains come out?
:::
