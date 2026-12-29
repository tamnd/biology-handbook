---
title: The enzymes that know the code
---

Put two dishes of white powder on the table, valine and isoleucine. You cannot tell them apart by eye. On paper they differ by one carbon atom and two hydrogen atoms, at the end of a short oily branch. A growing bacterium tells them apart thousands of times each second, and it rarely makes a mistake. The place where this happens is not the ribosome. It is a family of enzymes, and in most living things there is one for each of the twenty amino acids.

::: definition def:g2-08-synthetase (Aminoacyl-tRNA synthetase) {lean="none: an enzyme named by its work"}
An **aminoacyl-tRNA synthetase** is an enzyme that joins one kind of amino acid to the tRNAs that carry an anticodon for it.
:::

*Aminoacyl* is the chemist's word for an amino acid that is bound by its acid group. The enzyme for glutamine is called glutaminyl-tRNA synthetase, and so on through the twenty. A tRNA with its amino acid on is called loaded.

## Two steps and one ATP

An acid and an alcohol do not join in water without help. The balance lies on the side of the two loose parts. So the enzyme first spends an [[atp]]. Volume F3, Acyl transfer, showed the trick: put a good leaving group on the carbon of the acid group.

1. *Make it active.* The acid group of the amino acid attacks the first phosphate of ATP. Pyrophosphate leaves, written $\mathrm{PP_i}$. The amino acid now sits on AMP.
2. *Hand it over.* An OH group on the sugar of the last A of the tRNA attacks the carbon of the acid group. AMP leaves. The amino acid hangs on the tRNA by an ester bond.

In one line:
$$ \text{amino acid} + \text{tRNA} + \mathrm{ATP} \longrightarrow \text{aminoacyl-tRNA} + \mathrm{AMP} + \mathrm{PP_i} $$

A second enzyme cuts the pyrophosphate in two, so the way back is closed. In all, two energy-rich phosphate bonds are spent. The new ester bond holds enough energy to pay for the [[peptide-bond]] that comes later. The ribosome will not need ATP for that step.

## How an enzyme reads a tRNA

The amino acid fits a pocket, as in any enzyme. The tRNA is the harder part, for all tRNAs have the same L shape. Where does the enzyme look?

The enzyme for glutamine lies along the inner side of the L and touches both ends (@fig:g2-08-synthetase). In 1989 Mark Rould, John Perona, Dieter Söll and Thomas Steitz published its structure with the tRNA and ATP in place [@rould1989]. One end of the protein holds the tip where the amino acid goes, close to the ATP. The other end takes hold of the anticodon. It bends the loop open and pulls its three bases, C, U and G, apart, each into a pocket of its own [@rould1991].

::: figure fig:g2-08-synthetase {fig=g2-08-synthetase width=1 alt="Left: a large pale protein, drawn as the path of its chain, lies along the inner side of an L-shaped tRNA from the tip with the amino acid end to the anticodon. A small ATP lies beside the bent 3 prime end. The anticodon CUG at the lower end is held by the far end of the protein, 4.3 nanometres away from the ATP. Right: the two steps. An amino acid and ATP give an amino acid on AMP, and pyrophosphate leaves. Then the amino acid goes to the end of the tRNA, and AMP leaves."}
Left: the enzyme for glutamine of *E. coli* with its tRNA and ATP, from entry 1GTR [@rould1991]. Right: what happens at the ATP. The enzyme feels both ends of the L at once.
:::

In the coordinates 31 of the 74 letters that can be seen come within \qty{0.4}{nm} of the protein. They are the end of the tRNA, the acceptor stem, a part of the left arm and the anticodon. The ATP is \qty{4.3}{nm} from the middle of the anticodon. So this enzyme is the dictionary in person: one hand on the word, the other on its meaning.

Not every synthetase reads the anticodon. The one for alanine looks elsewhere, and this was found with a neat test.

::: evidence ev:g2-08-one-pair (What makes a tRNA a tRNA for alanine?)
*Question.* Which letters tell the enzyme for alanine that this tRNA is the right one?

*Method.* Ya-Ming Hou and Paul Schimmel changed letters of an alanine tRNA of *E. coli* and tested in cells and in a tube whether it still got alanine [@hou1988].

*Control.* The changed letters lay in many places of the molecule. So the group could see whether any change does harm, or only a certain one.

*Result.* One pair in the acceptor stem decided: a G in place 3 with a U in place 70. When it was replaced, alanine no longer went on. Then came the reverse test. They put this one pair into the tRNA for cysteine and into the tRNA for phenylalanine. Both now took alanine.

*Rules out.* That the enzyme needs the anticodon for alanine.

*Open.* Other enzymes look for other marks, one set for each amino acid. No short rule covers them all.
:::

A tRNA with this one pair and with the anticodon GAA reads the codons for phenylalanine and carries alanine. A cell full of it would put alanine where phenylalanine belongs. The code would be another one.

## Two sieves

Now back to the two powders. A pocket that fits isoleucine is a little too large for valine. The smaller valine slips in, holds on less well, and is sometimes joined to the tRNA. A pocket can keep out what is too big. It cannot well keep out what is too small.

The enzyme for isoleucine has a second site (@fig:g2-08-double-sieve). It is a narrow pocket that takes valine and has no room for isoleucine. What fits in there is cut off from the tRNA with water. In 1998 Osamu Nureki, Shigeyuki Yokoyama and co-workers saw both sites in crystals of the enzyme with isoleucine and with valine. The first sieve is in the main part of the protein, and the second in a part that sticks out from it [@nureki1998].

::: figure fig:g2-08-double-sieve {fig=g2-08-double-sieve width=1 alt="Three stages from left to right. Many amino acids of different size arrive. The first pocket takes isoleucine and the smaller valine and refuses the larger phenylalanine. The second pocket is narrower: valine goes in and is cut off with water, isoleucine is too large and stays on the tRNA. At the right a tRNA with isoleucine leaves."}
Two sieves of the enzyme for isoleucine. The first keeps out what is too large. The second catches what is too small.
:::

::: example ex:g2-08-two-sieves (What does the second sieve gain?)
Take made-up numbers. An enzyme joins 10,000 isoleucines and, by mistake, 100 valines to tRNA. The second site cuts off 98 of the 100 valines. It also cuts off 200 of the isoleucines, for no sieve is perfect. How often is the end product wrong, and what does it cost?

Wrong at the start: 100 of 10,100, about 1 in 101.

Left at the end: $100 - 98 = 2$ valines and $10000 - 200 = 9800$ isoleucines. Wrong are 2 of 9,802, or 1 in 4,901.

The mistakes became rarer by a factor of $4901/101 = 48.5$. The price is one ATP for each amino acid that is cut off again, here $98 + 200 = 298$ ATP for 9,802 good and bad products, or 3 in a hundred.
:::

Paying energy for a second look comes back twice: in Chapter 3, Copying DNA, and on the ribosome (@sec:a-ribosome-step-by-step). In cells the synthetases as a family put on a wrong amino acid about once in 10,000 to 100,000 times [@zaher2009].

::: check chk:g2-08-poison
A poison blocks the synthetase for isoleucine and nothing else. At which codons do the ribosomes of the cell stop first? Do they put another amino acid there?
:::
