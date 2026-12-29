---
title: Proteins that read the grooves
---

@fig:g2-11-fingers-on-dna is drawn from a crystal. The grey ladder is ten pairs of DNA. The folded chain on it is a piece of a protein from a mouse, called Zif268. It has three small parts, one after the other, and each part puts a short helix into the major groove. Because they hold on like fingertips, and because each has an atom of zinc in its middle, they are called *zinc fingers* [@pavletich1991].

::: figure fig:g2-11-fingers-on-dna {fig=g2-11-fingers-on-dna width=1 alt="A short double helix lies across the picture, its two strands in two shades of grey-blue. A protein chain winds along it in three parts of three colours. Each part has a thick helix that lies in the wide groove, and a small black ball, the zinc ion. Thin side chains reach from the helices to the bases. The letters GCG, TGG and GCG stand under the DNA."}
Three zinc fingers of the mouse protein Zif268 on DNA, from the coordinates of PDB entry 1AAY [@elrod1996]. The black balls are zinc ions. Side chains that touch a base are drawn in full.
:::

Zif268 belongs to a large group of proteins.

::: definition def:g2-11-transcription-factor (Transcription factor) {lean="none: a term of biology"}
A **transcription factor** is a protein that binds to a short sequence of DNA and changes how often a gene on this DNA is transcribed.
:::

The lac repressor and CAP of Chapter 10 are transcription factors of a bacterium. In us there are many more. A count of 2018 lists 1,639 human proteins that are known or likely to be transcription factors, about one in twelve of our protein genes. Nearly half of them, 747, hold DNA with zinc fingers of the kind in the drawing [@lambert2018].

## How a finger reads three letters

A zinc finger is about 30 amino acids long. So short a chain does not keep a shape by itself. Two cysteines and two histidines hold one zinc ion between them, and this knot keeps the finger folded. One side of it is an [[alpha-helix]]. It fits into the major groove, as Chapter 2 told you, and its side chains reach the edges of the bases.

Which side chain holds which letter can be read from the coordinates. Look for atoms that lie less than 3.4 ångströms apart, close enough for a hydrogen bond. On the strand 5'-GCGTGGGCG-3' this gives six contacts.

| Finger | Letters under it | Side chains and the letters that they hold |
| --- | --- | --- |
| third | G1 C2 G3 | arginine 180 with G1, arginine 174 with G3 |
| second | T4 G5 G6 | histidine 149 with G5, arginine 146 with G6 |
| first | G7 C8 G9 | arginine 124 with G7, arginine 118 with G9 |

Every finger takes three letters, and all six G of the strand are held. Arginine and guanine fit well, with two hydrogen bonds each. The first finger of the chain sits at the 3' end of the site, so protein and strand run in opposite directions. No base pair opens for this. The protein feels the edges, as you feel the rim of a coin in your pocket.

There is no simple table from amino acids to letters, as there is for codons. Neighbours and water change the fit.

## A short word is not an address

A site of nine letters sounds exact. Count how often it comes by chance.

::: example ex:g2-11-how-many-sites (How often does a nine-letter site come?)
*Question.* How many places in the human genome have the word GCGTGGGCG, if the letters came at random and all four were equally common?

*One place.* The chance that nine letters fit is $1/4^9 = 1/262144$.

*All places.* The genome has about 3,100 million base pairs [@nurk2022], and the word can lie on either strand. So there are $2 \times 3.1 \times 10^9 = 6.2 \times 10^9$ places to begin.

*Result.* $6.2 \times 10^9 / 262144 = 23651$, about 24,000 sites.

Real DNA is not random, and CG is rarer in ours than chance says. The true count is lower. But it is far above the number of genes that one factor controls.
:::

Most factors have sites of 6 to 12 letters [@lambert2018]. So one site by itself is a poor address. Three things make it better. Sites of several factors lie close together, and proteins that touch each other hold on longer. Many sites are packed away, as Section 5 will show. And each kind of cell has only some of the factors.

::: principle prin:g2-11-set-of-factors (The set decides) {scope="genes of plants, animals and fungi" evidence=ev:g2-11-lexa-gal4}
Which genes a cell reads depends on the whole set of transcription factors in it, and on which of their sites can be reached. One factor can stand beside hundreds of genes, and one gene listens to many factors.
:::

## Two halves with two jobs

What does a factor do once it sits there? It must touch something. In 1985 Roger Brent and Mark Ptashne took this apart with a hybrid of two proteins from distant living things. LexA is a repressor of *Escherichia coli*: it holds a DNA site, the *lexA* operator. GAL4 is an activator of yeast, and it opens genes for a sugar. Brent and Ptashne joined the DNA-binding part of LexA to a large part of GAL4 and made yeast cells produce it.

::: evidence ev:g2-11-lexa-gal4 (A hand from a bacterium, an arm from yeast)
*Question.* Can the part that holds DNA be separated from the part that starts transcription?

*Method.* Yeast cells made the hybrid protein. A test gene had the *lexA* operator beside its start, or it had none [@brent1985].

*Control.* Test genes without the operator. The logic also needs cells with LexA by itself, which holds the operator but has no part from GAL4. We read only the summary of the paper, and it does not name this second control.

*Result.* The test gene was read only when the hybrid was there *and* the operator was there (@fig:g2-11-hybrid-factor).

*Rules out.* That GAL4 needs its own way of holding DNA before it can act. Any hand will do, if it brings the arm to the place.

*Open.* What the arm touches. Later work found large protein assemblies that link factors to RNA polymerase. Volume G6 takes them apart.
:::

::: figure fig:g2-11-hybrid-factor {fig=g2-11-hybrid-factor width=1 alt="Four panels in two rows and two columns, each with a line of DNA and a gene. Rows: with the operator and without it. Columns: LexA only, and LexA joined to GAL4. Only the panel with the operator and the joined protein has a full arrow into the gene. The other three have dashed arrows."}
LexA holds the operator (orange), and the part from GAL4 (blue) starts the reading. The gene is read in one of four cases. This is a drawing of the logic, not of the shapes.
:::

The word *hybrid* also tells you something about life. A bacterium and a yeast have been apart for more than a billion years, and still the protein of one finds its site inside the other.

## One protein that changes a cell

If the set of factors decides, one added factor may change what a cell is. In 1987 Robert Davis, Harold Weintraub and Andrew Lassar looked for messages that are common in young muscle cells and absent from other cells. They put DNA copies of three of them into fibroblasts, cells of loose tissue. One was enough. The fibroblasts became cells of the muscle line, which can fuse and make the proteins of muscle [@davis1987]. The gene was named *Myod1*, and its protein, MyoD, is a transcription factor.

It does not work in every cell. MyoD finds its partners and its open sites in a fibroblast, and in some other cells it does not. Volume C1 told how four factors take a skin cell back to an early state. Each time it is the set that counts.

::: check chk:g2-11-one-finger-less
A chemist makes a Zif268 with only two fingers, the first and the second. Which letters would it still hold? How often would its site of six letters come in the genome by the count above?
:::

::: check chk:g2-11-hand-without-arm
Cells of yeast make the normal GAL4 and get, in addition, much of a GAL4 that holds DNA but has lost its arm. What happens to the genes for the sugar?
:::
