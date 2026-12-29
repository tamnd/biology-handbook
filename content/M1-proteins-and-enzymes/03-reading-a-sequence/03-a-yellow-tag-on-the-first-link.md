---
title: A yellow tag on the first link
---

On a column of damp powder sits a yellow band. It creeps down as the solvent runs through, and beside it creep two more. The bands are three amino acids, and each carries a dye that Sanger had put on a whole protein. This picture of three yellow bands, from 1945, told how many chains insulin has. It told it wrong at first, and that is part of the story.

## Count the links, and lose the order

A protein is a chain of amino acids joined by [[peptide-bond>|peptide bonds]], as Volume F3 told. Each link of the chain is what stays of an amino acid when it has lost a water in the joining. Biochemists call such a link a *residue*. We shall use this word from here on.

Boil a protein in strong acid for a day. Water breaks each peptide bond in a [[hydrolysis]], and the residues come free as amino acids. Then you can part them and count each kind. For the longer chain of cattle insulin such a count gives four leucines, three phenylalanines, three valines and so on, 30 residues in all.

What does the count not tell you? Take three residues, one each of A, B and C. They can stand in six orders: ABC, ACB, BAC, BCA, CAB, CBA. All six give the same count, for the acid has cut every bond at once. So a full hydrolysis answers "which and how many", and never "in which order".

## The two ends are not alike

There is a handhold. A chain has two ends, and they differ. At one end sits a free amino group, at the other a free carboxyl group. We call them the *amino end* (N) and the *carboxyl end* (C), and we write each sequence from N to C. Glycine-alanine and alanine-glycine are two different substances, as "on" and "no" are two words.

So if you can put a mark on the free amino group *before* the acid cuts, you can tell afterwards which residue stood first. The mark has to pass two tests. It must hold on to the amino group under conditions that leave the peptide bonds whole. And later it must survive the hot acid that breaks all these bonds.

Sanger found such a reagent, 1-fluoro-2,4-dinitrobenzene. It is a benzene ring with two nitro groups and one fluorine. In a mild base the free amino group is a good [[nucleophile]]. It attacks the carbon of the ring that carries the fluorine, and the fluorine leaves. @fig:m1-03-yellow-tag shows the result: the ring now sits on the nitrogen of the first residue. The bond between the ring and the nitrogen is much harder to break with acid than a peptide bond. And the product is bright yellow [@declercq2026].

::: figure fig:m1-03-yellow-tag {fig=m1-03-yellow-tag width=1 alt="Panel a: on the left a benzene ring with a fluorine and two nitro groups, plus the amino end of a chain, drawn as H2N, CH with R1, C double bond O, NH and chain. An arrow leads to the product on the right, in which the ring sits on the nitrogen of the first residue. HF has left. Panel b: a chain of six beads with letters F, V, N, Q, H, L. A yellow flag sits on the first bead F. An arrow marked hot acid leads to six single beads, and the flag still sits on F."}
(a) The reagent puts its ring on the free amino group at the start of the chain. The bond in colour is new. (b) Hot acid cuts all peptide bonds, and the flag stays on the residue that was first. The beads are signs and not to scale.
:::

::: pitfall pit:m1-03-lysine-tag (Lysine takes the tag as well)
The side chain of lysine ends in an amino group of its own. So each lysine is tagged too, wherever it stands in the chain. But a lysine in the middle has the ring on its side chain only, and that yellow substance travels at its own speed.
:::

## Three yellow bands

::: evidence ev:m1-03-yellow-bands (Which residues stand first in insulin?)
*Question.* Has insulin one kind of chain or several, and with which residue does each begin?

*Method.* Sanger let the reagent act on insulin from cattle, removed what had not reacted, and cut the yellow protein with hot acid. The yellow amino acids were taken out with ether, parted on columns and compared [@sanger1945].

*Control.* Each amino acid with the tag was made pure and run through the same columns. A band of insulin had to travel like one of these known substances.

*Result.* There were three yellow products. Two had the ring on the first nitrogen: glycine and phenylalanine. The third was lysine with the ring on its side chain. No other residue stood at a free amino end.

*Rules out.* That insulin is a random mixture of chains. Then many kinds of residue would stand first, and there would be up to twenty kinds of yellow bands.

*Open.* The bands show the *kinds* of first residue. To get the number of chains, you must also know the mass of the molecule. This number was wrong in 1945.
:::

::: example ex:m1-03-count-the-chains (From tags to chains, and a mistake)
In 1945 the mass of insulin was taken as 12,000 grams per mole. For each 12,000 grams there were six tagged nitrogens in round numbers: two glycines, two phenylalanines, two side chains of lysine. *How many chains?* A chain has one free amino end, so there are $2 + 2 = 4$ chains. This is what the paper reported.

Later the mass turned out to be half as large. The sequence gives 5,734 grams per mole. So in one molecule there are
$$ 4 \times \frac{5734}{12000} = 1.91 $$
chains, which means two, for chains come whole.

*What was wrong?* The tag and the bands were right. The number of tags for each gram was right too. The error came in with a number from another method.
:::

So insulin has two chains. One begins with glycine and is called the A chain. The other begins with phenylalanine and is called the B chain. In the same years people tested other proteins, and each had its own first residue or two. Sanger wrote that no rule seemed to define which residue stands there, and that the same would probably hold for the other places in the chain [@garciasancho2010].

The tag reads one residue at the start and nothing behind it. The acid takes the rest apart. Could you use less acid?

::: check chk:m1-03-which-first
A pure peptide of five residues holds one each of G, A, K, F and L. With the tag and hot acid you get two yellow products: F with the ring on its first nitrogen, and K with the ring on its side chain only. What do you know about the order, and what do you not know?
:::
