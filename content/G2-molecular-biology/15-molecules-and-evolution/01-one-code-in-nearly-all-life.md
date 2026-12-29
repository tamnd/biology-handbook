---
title: One code in nearly all life
---

A fine needle of glass goes into an egg cell of a frog. The egg cell is as large as the head of a pin. The needle sets free a droplet with a message, and the message comes from the young red blood cells of a rabbit. Then the needle leaves, and the cell lies in its dish as before.

What does it do with a message from a rabbit? It reads it. John Gurdon and co-workers found in 1971 that such cells make rabbit [[haemoglobin>]] chains [@gurdon1971]. The cell had never made blood. Its ribosomes, its transfer RNAs and its enzymes are those of a frog, and still each word of the rabbit gives the right amino acid.

## The same words in three animals and a bacterium

In 1967 the code of *Escherichia coli* was known, and one could ask whether others use the same. Richard Marshall, Thomas Caskey and Marshall Nirenberg put the question to the [[transfer-rna|transfer RNAs]] themselves.

::: evidence ev:g2-15-three-trnas (Does transfer RNA of other living things read the same words?)
*Question.* Do transfer RNAs of a frog and a guinea pig answer to the same codons as those of a bacterium?

*Method.* Short pieces of RNA of three letters, 50 different ones, were put on ribosomes. Transfer RNA from the liver of *Xenopus laevis*, from the liver of the guinea pig or from *Escherichia coli* was added, loaded with an amino acid. A triplet holds the transfer RNA that fits it, and the amount held was measured [@marshall1967].

*Control.* The ribosomes were the same in the three sets, so a difference must come from the transfer RNA.

*Result.* The three sets answered to almost the same codons. They differed in how strongly some of the transfer RNAs were held.

*Rules out.* That each great group of living things has invented its own code.

*Open.* Only three species, and 50 of the 64 codons. A rare exception could still hide elsewhere.
:::

Why is this so telling? Chapter 8, Translation, showed that nothing in a codon looks like its amino acid. The two sit at opposite ends of an adaptor, and an enzyme joins them. Give the adaptor another amino acid, and the ribosome uses it without complaint. So chemistry, as far as we know it, would allow a great many tables.

::: estimate est:g2-15-how-many-codes (How many tables are possible?)
Each of the 64 codons can stand for one of 20 amino acids or for a stop. That is 21 choices for each codon, and the choices multiply:
$$ 21^{64} \approx 4.2 \times 10^{84}. $$
Not each of these tables is of use, for some leave out an amino acid. If all 21 meanings must occur, about $1.5 \times 10^{84}$ remain. The number of tables that would work in a cell is not known. But even a tiny share of such a number is large.
:::

If a frog and a bacterium had their codes from separate beginnings, a match of table with table would be beyond belief. There are two ways out. Either there is a hidden reason that favours this table, or both have it from a shared ancestor. The second is the simple one, and @sec:why-the-code-is-hard-to-change comes back to the first.

::: principle prin:g2-15-shared-code (One code, one origin) {scope="cells and viruses examined so far; the exceptions are small changes of the same table" evidence=ev:g2-15-three-trnas}
All known cells read their messages with the same genetic code or with a slightly changed form of it. Taken with the free choice of the table, this is strong evidence that all life known today has a [[common-ancestor>|common ancestor]] that already used this code.
:::

## Count the exceptions

Chapter 7, The genetic code, met the exceptions: the code of our own mitochondria, and those of *Mycoplasma* and of some ciliates. Here we count them all, as far as they are on record. Andrzej Elzanowski and Jim Ostell keep a list of the known tables [@ncbicodes2026]. Version 4.5 has 27, the standard one included.

::: definition def:g2-15-codon-reassignment (Codon reassignment) {lean="none: a term of biology"}
A **codon reassignment** is a change in evolution by which a [[codon|codon]] takes another meaning than before in a line of living things.
:::

@fig:g2-15-code-changes shows all 64 codons. A dark field means that many tables of the list give this codon another meaning than the standard code does. We counted them from the list itself.

::: figure fig:g2-15-code-changes {fig=g2-15-code-changes width=1 alt="A grid of the 64 codons, in four blocks of rows by the first letter and four columns by the second letter. Most fields are white. Thirteen are shaded and carry a number: UGA 15, UAG 10, UAA 8, AGA 8, AGG 8, AUA 5, CUG 3, AAA 3, and UUA, UCA, CUU, CUC and CUA 1 each. The three stop codons have a thick frame."}
In how many of the 26 other tables does a codon have another meaning? The three codons in thick frames are the stops of the standard code. Data set `code-tables`, counted from version 4.5 of the list [@ncbicodes2026].
:::

Three things strike the eye. First, 51 of the 64 codons mean the same in all 27 tables. Secondly, the changes pile up in a few places. UGA has another meaning in 15 tables, and all three stops are among the top five. Thirdly, there is no wholly new table among them. The one that differs most, in the mitochondria of yeast, has six changed words.

::: example ex:g2-15-one-message-five-codes (One message, five readings)
A made-up message reads AUG UGA CUG AUA AGA UAA. What does it give?

*Standard code.* AUG is methionine, and UGA is a stop. The product is a single methionine.

*Mitochondria of vertebrates.* UGA is tryptophan, CUG is leucine, AUA is methionine, and AGA stops. So Met-Trp-Leu-Met.

*Mitochondria of yeast.* UGA is tryptophan, CUG is threonine, AUA is methionine, AGA is arginine, and UAA stops. So Met-Trp-Thr-Met-Arg.

*Mycoplasma.* Only UGA has changed, to tryptophan. So Met-Trp-Leu-Ile-Arg.

*Nucleus of a ciliate such as Tetrahymena.* UGA is the only stop there, so the reading ends at the second codon with a single methionine.

The same letters give four different products. You must know whose message it is before you translate.
:::

A list like this holds only what somebody has looked for. A search through more than 250,000 genomes of bacteria and archaea found five changes that were not on it before. Its authors count more than 30 lines of life in which the code has changed [@shulgina2021].

So the code is not universal to the last word. Does this weaken the argument for a shared ancestor? Look at the pattern once more. If codes had begun apart, they would differ all over. These are one table with a few words painted over, and each change sits on a small branch among relatives that have the standard code. That is what late changes of an old inheritance look like.

::: check chk:g2-15-why-not-chemistry
Suppose somebody found that each amino acid sticks by itself to its own codon and to no other. What would that do to the argument that the shared code shows a shared ancestor?
:::

::: check chk:g2-15-read-the-grid
Look at @fig:g2-15-code-changes. In which of the four columns are most of the changed codons? Give one reason why a change of a stop codon may do less harm than a change of a codon for an amino acid.
:::

::: check chk:g2-15-frog-and-yeast
A message for beta-globin is put into two cells: an egg cell of a frog, and a yeast in whose nucleus CUG stands for serine. Which of them makes the right chain? What goes wrong in the other?
:::
