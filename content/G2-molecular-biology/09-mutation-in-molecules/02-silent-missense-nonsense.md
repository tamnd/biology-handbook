---
title: Silent, missense, nonsense
---

Take a pencil and write GAG on a sheet of paper. This is codon 7 of beta-globin. Now change one letter, and write down each codon that you can reach. For the first letter there are three: AAG, CAG, TAG. The second and the third letter give three each. So GAG has nine neighbours, and @fig:g2-09-nine-neighbours shows them all.

::: figure fig:g2-09-nine-neighbours {fig=g2-09-nine-neighbours width=1 alt="The codon GAG, Glu, stands at the top. Under it are three columns of three boxes. First letter changed: AAG Lys, haemoglobin C; CAG Gln, Machida; TAG stop, in black. Second letter changed: GTG Val, haemoglobin S; GCG Ala, G-Makassar; GGG Gly. Third letter changed: GAT Asp; GAC Asp; GAA Glu, in white because it is silent. The seven boxes with another amino acid are grey."}
The nine codons that differ from GAG in one letter. White: the same amino acid. Grey: another amino acid. Black: a stop. Four of the grey boxes carry the name of a haemoglobin that has been found in people.
:::

Four of the nine have names, because people carry them. You know haemoglobins S and C and G-Makassar. Haemoglobin Machida, with glutamine, was found in a family in Japan [@harano1982].

## Three classes

The nine neighbours fall into three classes. The classes ask one thing only: what does the codon say after the change?

::: definition def:g2-09-three-classes (Silent, missense and nonsense) {lean="none: terms of genetics, not a mathematical statement"}
A **silent mutation** changes a codon into another codon for the same amino acid. A **missense mutation** changes it into a codon for another amino acid. A **nonsense mutation** changes it into a stop codon.
:::

A silent mutation is also called a synonymous one. GAG to GAA is silent: both mean glutamate. GAG to GTG is missense. GAG to TAG is nonsense, because the ribosome finds no transfer RNA for TAG, a release factor binds, and the chain ends there.

The three words speak about codons. They do not say how much harm a change does. A missense change can be as harmless as G-Makassar or as grave as haemoglobin S, and @sec:mutations-that-break-a-splice shows a "silent" change that causes a disease.

## The first stop that was found in people

In the 1970s many people were known whose red cells hold no beta-globin at all, or too little. The disease is called beta-thalassaemia. In some of these people a beta-globin message was there, and still no chain was made.

::: evidence ev:g2-09-codon-seventeen (A stop in the message of a person with thalassaemia)
*Question.* Judy Chang and Yuet Wai Kan had red blood cells from a person who made no beta-globin and yet had a beta-globin message. Does this message carry a mistake that stops the ribosome [@chang1979]?

*Method.* They read the sequence of the message from its start on through the first 74 codons after ATG.

*Control.* The normal beta-globin message, which had been read before, gives the letters to compare with.

*Result.* In the triplet for amino acid 17 of the finished chain, AAG for lysine had become UAG, a stop.

*Rules out.* The gene is not missing, and its copying has not failed. One letter was enough to turn a message into one that gives no useful chain.

*Open.* The sequence does not show how the cell treats such a message. @sec:changes-outside-the-coding-part comes back to this.
:::

In the names of today this is c.52A>T, p.Lys18Ter, where Ter stands for a stop. The chain ends after 17 amino acids, with the first methionine, where a whole one has 147.

## All the changes there are

One codon has nine neighbours. The code has 61 codons for amino acids. So there are $61 \times 9 = 549$ changes of one letter that begin at a sense codon. How many of them are silent, missense and nonsense? @fig:g2-09-count shows the result.

::: figure fig:g2-09-count {fig=g2-09-count width=1 alt="Three bars of the same length, 183 changes each. First letter: 8 silent, 166 missense, 9 stop. Second letter: no silent, 176 missense, 7 stop. Third letter: 126 silent, 50 missense, 7 stop. Silent is white, missense grey, stop black."}
All 549 changes of one letter in the 61 sense codons, sorted by the place of the letter in the codon.
:::

| Letter | Silent | Missense | Nonsense | Sum |
| --- | --- | --- | --- | --- |
| first | 8 | 166 | 9 | 183 |
| second | 0 | 176 | 7 | 183 |
| third | 126 | 50 | 7 | 183 |
| all | 134 | 392 | 23 | 549 |

So 134 of 549 changes are silent, which is 24 percent. This answers the first prediction: about a quarter. Another 71 percent are missense, and 4 percent are nonsense. Nearly all the silent changes lie at the third letter. No change of the second letter is silent.

You can check one of these numbers by hand.

::: proposition prop:g2-09-changes-to-a-stop (Twenty-three changes lead to a stop) {lean="none: a finite count that the proof does by hand"}
In the standard code, exactly 23 of the 549 changes of one letter in a sense codon give a stop codon.
:::

::: proof
Go backwards. Each change from a sense codon to a stop is, seen from the other end, a change from a stop to a sense codon. There are three stops, TAA, TAG and TGA. Each has nine neighbours, so there are $3 \times 9 = 27$ changes that begin at a stop. Some of them end at another stop. TAA and TAG differ in one letter, and so do TAA and TGA. TAG and TGA differ in two. These two pairs count in both directions, which makes $2 \times 2 = 4$. The other $27 - 4 = 23$ lead to a sense codon. Turn each of them round, and you have all the changes from a sense codon to a stop.
:::

The table counts each codon once. A real gene uses some codons often and others not at all, and its mutations do not come at the same rate for each letter. In the 147 codons of beta-globin there are $147 \times 9 = 1323$ possible changes. Of these 323 are silent, 966 missense and 34 nonsense. The shares are 24, 73 and 3 percent, close to those of the whole table.

::: simulation sim:g2-09-onebase (All changes of one base, and then random ones) {sim=onebase}
The program `onebase` goes through the 61 codons for amino acids and makes all 549 changes of one base. It counts 134 silent, 392 missense and 23 nonsense changes. Then it does the same with the coding sequence of human beta-globin [@ensembl2026], and finds 323, 966 and 34 among 1,323 changes. Finally it changes bases of this gene by chance, each time in the healthy gene. With 10,000 changes and the seed 20270101 it gets 24.27 percent silent, 73.30 percent missense and 2.43 percent nonsense ones. The exact shares are 24.41, 73.02 and 2.57 percent. The list of all 549 changes is in `sims/G2/onebase/out/code.csv`.

*What it leaves out.* The program knows codons and nothing else. It has no introns, no splice sites, and no lost or added bases. Each base has the same chance to change, while in a real genome this chance depends on the neighbours. The class does not say how much harm a change does. And in people we see only the changes that selection has let through.

*What to change.* In the folder `sims`, run `go run ./G2/onebase -change 20T`. The last line shows the change of sickle cell disease, from GAG to GTG in codon 7. Then run it with `-transition 4`. Each change between A and G or between C and T now comes four times as often as each other change. The exact share of silent changes goes up to 30.12 percent. Look at the third base of GAG and GAA, and say why.
:::

## Why neighbours are often alike

Missense is the largest class by far. Two facts make many of these 392 changes mild. One lies in the code, and one in the proteins.

Look at the third letter. Fifty missense changes remain there, and most of them join two amino acids of the same kind. GAG and GAT differ in the third letter, and they mean glutamate and aspartate, two acids. Now look at @fig:g2-09-second-letter, panel (a). Each amino acid stands there at a height that says how much its side chain avoids water. The number comes from the scale of Kyte and Doolittle, from 4.5 for isoleucine down to -4.5 for arginine [@kytedoolittle1982].

::: figure fig:g2-09-second-letter {fig=g2-09-second-letter width=1 alt="Panel a: a chart with the hydropathy from -4.5 to 4.5 on the vertical axis and the second letter of the codon, T, C, A or G, on the horizontal one. The amino acids of T, namely I, V, L, F and M, all lie high. Those of C, A T S P, lie in the middle. Those of A, Y H N D Q E K, lie low. Those of G are spread, with C high and R lowest. Panel b: four bars with the mean step in hydropathy of a missense change: first letter 1.7, second letter 4.0, third letter 1.4, and any two amino acids 3.5."}
The code keeps like with like. (a) The amino acids, sorted by the second letter of their codons. High means that a side chain avoids water. (b) The mean size of the step on this scale for a missense change at each letter. White: the mean step between any two different amino acids. Computed from the standard code and the scale of Kyte and Doolittle.
:::

The second letter sorts the amino acids. With T in the middle, all five avoid water. With A in the middle, all seven lie below zero. So a change of the first or third letter keeps you in one column, and it often leads to a side chain of the same kind. Panel (b) gives the mean step: 1.7 for the first letter and 1.4 for the third. Two amino acids that you draw at random lie 3.5 apart. A change of the second letter takes you to another column, and there the mean step is 4.0.

The sickle change is of this last kind. It is a change of the second letter, from the column of A to the column of T. Glutamate stands at -3.5 and valine at 4.2. The step is $4.2 - (-3.5) = 7.7$. Only 24 of the 392 missense changes make a step as large as this or larger.

Is this order an accident? You can test that. Shuffle the 20 amino acids among the blocks of the table, and calculate the mean step again. In 20,000 shuffled codes that we made for this book, fewer than one in a hundred did better than the real one, by the mean of the squared steps. Stephen Freeland and Laurence Hurst did it with more care in 1998. They gave more weight to the errors that happen more often in translation. Then one random code in a million beat the real one [@freelandhurst1998]. They took this as a sign of selection on the code long ago. How the order came about is open, and Chapter 15, Molecules and evolution, returns to it.

## What the protein tolerates

The second fact lies in the protein. A side chain on the outside, in a loop far from the active place, can often be exchanged. This was measured on the *lac* repressor of *Escherichia coli*, a protein that Chapter 10 will need. Piotr Markiewicz and co-workers put 12 or 13 different amino acids at each of 328 places, one at a time, and tested more than 4,000 altered repressors [@markiewicz1994]. Two long regions were extremely sensitive. One of them holds the DNA, and the other is the core. Between them lay stretches of 6 to 14 residues where nearly any amino acid would do.

So the code tells you which amino acid comes, and the protein decides what this does. Both G-Makassar and haemoglobin S exchange the same glutamate on the surface of the chain. Alanine is small and leaves the surface as it was. Valine fits into a pocket of a neighbour molecule, and so the molecules stack into fibres. No table of codons could tell you that.

::: pitfall pit:g2-09-mild-on-average (Mild on average is no promise)
The mean step says something about all changes together. It says nothing sure about one change in one person. A small step at a sensitive place can destroy an enzyme, and a large one in a loop can do nothing. For one variant you need evidence about that variant.
:::

::: check chk:g2-09-tgg
TGG is the only codon for tryptophan. How many of its nine neighbours are silent, missense and nonsense?
:::

::: check chk:g2-09-hbe-class
Haemoglobin E has c.79G>A. The codon is GAG. Which class is the change, and which step does it make on the scale of Kyte and Doolittle? (Lysine stands at -3.9.)
:::

::: check chk:g2-09-no-silent-second
Why can a change of the second letter never be silent? Look for two codons of one amino acid that differ in the second letter, and mind the stops.
:::
