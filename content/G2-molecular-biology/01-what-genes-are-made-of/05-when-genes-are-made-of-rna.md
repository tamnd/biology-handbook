---
title: When genes are made of RNA
---

A tobacco leaf should be evenly green. This one is a patchwork of light and dark patches, and the plant stays small. The cause is a virus, *Tobacco mosaic virus*, TMV for short. Rub juice from this leaf onto a healthy one and the pattern comes back there.

Chemists loved this virus, because there is so much of it in a sick leaf and because it is so simple. Under the electron microscope it is a stiff rod, \qty{300}{nm} long and \qty{18}{nm} thick [@culver2002]. Two kinds of molecule make it up: many copies of one small protein, and one long chain of nucleic acid. And when they tested the nucleic acid, it was not DNA. It was RNA.

RNA is a near relative of DNA. Its sugar has one oxygen atom more, and in place of the base thymine it has uracil. Chapter 2, The double helix, shows both. In a cell, genes are DNA and RNA has other work. So what are the genes of a virus that has no DNA at all?

::: example ex:g2-01-rod-by-numbers (The rod by numbers)
The RNA has 6,395 nucleotides [@goelet1982], and the coat has 2,130 copies of the protein [@culver2002].

*How many nucleotides for each protein?* $6395/2130 = 3.0$. Each protein holds on to three nucleotides, and so the RNA winds through the whole rod.

*How much of the rod is RNA?* A nucleotide in RNA has a mass of about 321 units, and one coat protein about 17,500 [@uniprottmvcoat]. So the RNA weighs $6395 \times 321 = 2.05 \times 10^{6}$ units, and the coat $2130 \times 17500 = 3.73 \times 10^{7}$. The share of the RNA is
$$ \frac{2.05}{2.05 + 37.3} = 0.052, $$
about 5 percent. In this virus the gene is a thin thread in a heavy cable. Whoever says "it is only 5 percent, so it cannot matter" would have been wrong.
:::

## The thread without its coat

::: evidence ev:g2-01-naked-rna (RNA without protein starts an infection)
*Question.* Can the RNA of TMV start an infection without the protein?

*Method.* In 1956 Alfred Gierer and Gerhard Schramm in Tübingen took the protein away from the virus and tested the RNA on tobacco leaves.

*Control.* Tests for leftover whole virus and leftover protein in the RNA.

*Result.* The leaves became sick, and the new virus was whole again, with RNA and coat. The naked RNA was much weaker than the same amount in whole virus, about 2 percent as active [@gierer1956] [@creager2022].

*Rules out.* That the coat protein must come along for new coat protein to be made.

*Open.* Why the naked RNA is so weak. One reason is easy to name: enzymes that cut RNA are nearly everywhere, and the coat keeps them away.
:::

We know the details of this work from a later review and not from the letter of 1956 itself.

Look at the result once more. Only RNA went in. Out came RNA *and* the right protein. So the RNA carries what is needed to make the protein. That is what we ask of a gene.

## Swap the coats

Heinz Fraenkel-Conrat in Berkeley came from another side. In 1955 Fraenkel-Conrat and Robley Williams had taken the virus apart and put the two parts together again, and rods had formed that could infect [@fraenkelconrat1955]. If you can put a virus together, you can also put the wrong parts together. TMV has strains whose coat proteins differ in their amino acids. What happens to a virus with the RNA of one strain in the coat of another? @fig:g2-01-coat-swap shows two such pairs.

::: figure fig:g2-01-coat-swap {fig=g2-01-coat-swap width=1 alt="Two rows. Row 1: RNA of strain A in light grey and a coat of strain B with dots are joined to a rod. An arrow leads to a leaf with patches. The new rods have RNA of strain A and a plain coat of strain A. Row 2: RNA of strain B and a plain coat of strain A are joined to a rod. After the leaf the new rods have RNA of strain B and a dotted coat of strain B. In both rows the coat of the new rods follows the RNA."}
Mixed viruses. In both rows the new coat is that of the strain that gave the RNA. The coat that the virus wore when it came in leaves no trace in its offspring.
:::

::: evidence ev:g2-01-mixed-viruses (The new coat follows the RNA)
*Question.* Which part of the virus decides what coat its offspring have?

*Method.* RNA from one strain was put into the coat of another, and the mixed virus went onto leaves. The coat protein of the new viruses was examined: its amino acids, and which antibodies bound to it.

*Control.* The same with RNA and coat of one strain.

*Result.* The offspring always had the coat of the strain that gave the RNA [@fraenkelconrat1957] [@creager2022].

*Rules out.* That the coat protein is copied from the coat protein.

*Open.* How a chain of nucleotides decides the order of the amino acids. Chapter 7, The genetic code, answers it.
:::

This is the same trick as Griffith's, thirty years later. Two kinds that can be told apart are mixed, and you watch whose trait comes out. In 1928 it was the type of the coat of a bacterium. Here it is the coat of a virus. You can read @fig:g2-01-coat-swap like a cross in Volume G1, with one parent for the RNA and the other for the coat.

## What we can say now

::: principle prin:g2-01-nucleic-acid (Genes are nucleic acid) {scope="all known cells, and the viruses examined so far" evidence=ev:g2-01-blender}
Genes are made of nucleic acid. In every known cell the genes are DNA. In viruses they are DNA or RNA, depending on the virus.
:::

This rests on far more than three old experiments. The strongest test turns the question round: make DNA from its base sequence, without a parent, and see whether it acts. In 2010 a group in the United States built a whole bacterial chromosome of 1.08 million base pairs, from a sequence in a computer. It replaced the DNA of a related bacterium. The cells that grew had the traits written in the new DNA, and passed them on [@gibson2010]. Nobody has a doubt left there about a trace of a gene made of protein.

The principle has an edge, and it is worth knowing. A trait can sometimes pass on without a change in the sequence of the DNA, as Volume G7 tells. And a few proteins, the prions, can force their shape on others of their kind. Neither makes a new gene, and both need a gene for the molecules they work on.

The three experiments leave the greatest question untouched. We know what a gene is made of. How can a chain of four kinds of nucleotide carry a trait, and how is it copied? For that one must know its shape, and Chapter 2 begins there.

::: check chk:g2-01-two-per-cent
The naked RNA had about 2 percent of the activity of the whole virus. A doubter says: "So 98 percent of the gene is the protein." What is wrong with that?
:::

::: check chk:g2-01-coat-of-offspring
A mixed virus has the RNA of strain B and the coat of strain A. Its offspring infect a second leaf. Which coat do the viruses in the second leaf have?
:::

::: check chk:g2-01-same-design
Name what the experiment with the mixed viruses and the experiment of Griffith have in common, and one way in which the later one tells more.
:::
