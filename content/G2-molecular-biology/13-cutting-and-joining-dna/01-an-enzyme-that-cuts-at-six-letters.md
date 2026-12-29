---
title: An enzyme that cuts at six letters
---

Here are two dishes, each covered with a lawn of *Escherichia coli*. On the first grows strain C, on the second strain K-12. You pour the same number of phages on both. The phages are of the kind lambda, and they come from cells of strain C.

On the first dish, 5,000 clear spots appear. Each spot is a place where a phage has multiplied and killed its hosts. On the second dish there is *one* spot [@murray2000]. The phages had reached the cells of K-12 too. Something in K-12 stopped nearly all of them.

## The one that came through

Take phages from this one spot, and pour them on K-12 again. Now nearly all of them multiply. What has changed? Your first idea may be a mutation: one phage in 5,000 had a changed gene, and it could live in K-12. Volume G1 taught you to think so.

The idea makes a prediction. A mutation is written in the DNA, so it stays when the phage goes through another host. Around 1950 Salvador Luria and Mary Human, and then Giuseppe Bertani and Jean Weigle, made this test with several phages and hosts [@luriahuman1952; @bertaniweigle1953].

::: evidence ev:g2-13-host-mark (A mark that the host gives)
*Question.* Has the phage that came through a changed gene, or does it carry a mark from its last host?

*Method.* Grow lambda on K-12. Then let it grow for one round in strain C, and pour the offspring on K-12 again.

*Prediction.* A changed gene stays, and the offspring multiply in K-12. A mark from the host is lost with the change of host, and the offspring are stopped again.

*Control.* The same phages on strain C, which stops none of them. It tells how many live phages were poured.

*Result.* Phages from K-12 multiply equally well in K-12 and in C. After one round in C, only about 1 in 5,000 multiplies in K-12 [@murray2000]. And all of them come back when they have gone through K-12 once.

*Rules out.* A mutation. One round of growth cannot turn back a changed gene in nearly all of the offspring.

*Open.* What the mark is, and what stops the phages without a mark.
:::

The growth of the phage was *restricted* by the host, and from this word the enzymes of this chapter have their name. In 1962 Werner Arber and Daisy Dussoix in Geneva found where the mark sits. It is on the DNA of the phage. And when phage DNA without the mark enters the cell, it is broken down [@arberdussoix1962; @dussoixarber1962].

The mark is small. It is a methyl group, one carbon with three hydrogens, on a base inside a certain short word of the DNA. You know such an act as [[methylation]] from Volume F3. The base still pairs as before, so the text does not change.

## A pair of enzymes

So the cell needs two tools. One puts the marks on, and one cuts where a mark is missing (@fig:g2-13-defence).

::: definition def:g2-13-restriction-enzyme (Restriction enzyme) {lean="none: a term of molecular biology"}
A **restriction enzyme** is an [[enzyme]] of a bacterium that recognises a short sequence in double-stranded DNA and cuts both strands. A partner enzyme of the same cell adds a methyl group to a base in this sequence, and then the restriction enzyme does not cut there. The short sequence is the *site* of the enzyme.
:::

::: mechanism mech:g2-13-restriction (How a cell cuts foreign DNA and spares its own)
1. Each site in the DNA of the cell carries its methyl groups. After copying, the old strand still has the mark and the new strand has none. The mark on one strand is enough to hold back the cut. The partner enzyme soon marks the new strand too.
2. A phage injects its DNA. The phage grew in a cell with other enzymes, so its sites have no marks.
3. The restriction enzyme cuts both strands at such a site. Other enzymes eat the pieces from their ends, and the infection is over.

::: figure fig:g2-13-defence {fig=g2-13-defence width=1 alt="One long cell with two scenes. Left, 1: a grey ring of DNA with small blue dots on it, and a plum enzyme beside it that has not cut. Right, 2: an empty phage stands on the wall, and its orange DNA has come in. The orange DNA has no dots, and three plum enzymes have cut it into four pieces, 3."}
One enzyme and two kinds of DNA. (1) The DNA of the cell has marks. (2) The DNA of a phage comes in without marks. (3) It is cut. This is a drawing and not to scale.
:::
:::

It is a race. Now and then the partner enzyme reaches the sites of a phage before they are cut. Then the DNA has its marks, and all the offspring have them too. That was the one spot on the second dish.

## Six letters, the same on both strands

The enzyme of K-12 is of a kind called type I. It recognises its site but cuts far away from it, at no fixed place. For taking a gene out this is of little use. The useful kind was found in 1970. Hamilton Smith and Kent Wilcox in Baltimore purified an enzyme from *Haemophilus influenzae* that cut foreign DNA and left the DNA of its own cell whole [@smithwilcox1970]. Thomas Kelly and Smith then read the letters at the cut [@kellysmith1970]. The enzyme cuts *inside* its site, and always at the same bond. Such enzymes are of type II, and from here on we speak of them only.

The best known is EcoRI, which Robert Yoshimori, a student in the laboratory of Boyer, purified [@loenen2014]. The name tells its source: *E. coli*, strain R, enzyme one. Its site is

5'-GAATTC-3'

3'-CTTAAG-5'

Read the upper strand from its 5' end: GAATTC. Now read the lower strand from *its* 5' end, that is from the right: GAATTC again. The site is the same on both strands. A sequence that reads the same on both strands, each from 5' to 3', is called a *palindrome*.

You see the reason in the shape of the enzyme (@fig:g2-13-ecori-on-dna). EcoRI is made of two like chains that hold each other. Turn the pair by half a turn, and it looks the same. The DNA with the palindrome looks the same after this half turn too. So each half of the enzyme meets the same letters and cuts the same bond, one half on each strand.

::: figure fig:g2-13-ecori-on-dna {fig=g2-13-ecori-on-dna width=1 alt="Left, a protein of two like folded chains, one dark plum and one light plum, that sits like a clamp round a short double helix in two shades of grey-blue. The helix lies across the page. Two red dots mark the cuts, one on each strand. A bar shows 2 nanometres. Right, the site as letters: G A A T T C above and C T T A A G below, with a red cut after the G of each strand."}
EcoRI on its DNA, drawn from measured coordinates [@pdb1ckq]. One chain is dark and one is light. The red dots are the two bonds that the enzyme cuts. Right, the same cuts in letters.
:::

How does the enzyme know its site from a wrong one? It feels the edges of the bases in the groove. The first detailed structure showed twelve [[hydrogen-bond|hydrogen bonds]] between protein and bases, two for each of the six pairs [@mcclarin1986]. Change one pair, and at least one of these bonds is lost. The enzyme does not bend the DNA into the right place for the cut, and it slides on. What it cuts is the backbone, a [[phosphodiester-bond]].

::: check chk:g2-13-palindromes
Which of these are palindromes: GGATCC, GATTAC, AAGCTT, GGAACC? Write the other strand of each from its 5' end.
:::

## How often does a site turn up?

Suppose that each letter of a DNA is drawn by chance, with one chance in four for each base. A given place then begins GAATTC with the chance

$$\left(\frac{1}{4}\right)^{6} = \frac{1}{4096}.$$

So you expect one site in about 4,100 letters.

::: example ex:g2-13-sites-in-lambda (Sites in a real phage)
The DNA of lambda has 48,502 base pairs [@sanger1982]. You expect $48502/4096 = 11.8$ sites for an enzyme with six letters. We counted in the sequence [@enalambda]. EcoRI has 5 sites, HindIII has 6, and BamHI has 5. The enzyme PstI, from another species, has 28.

The formula gives the right size but not the right number. DNA is no row of letters drawn by chance. The chance model tells what to expect *before* you look, and a large gap between it and the count is a question. Has selection taken sites away from phages that meet the enzyme often? Two or three enzymes cannot tell.
:::

Now turn to your first prediction. For 4.6 million letters the formula gives about 1,100 sites. A bacterium with an enzyme for them lives only because each of them has its mark. Make this argument once more for a mutant:

::: check chk:g2-13-lost-partner
A cell of a strain with EcoRI loses the gene of the partner enzyme and keeps the gene of the enzyme that cuts. What happens in the generations after that? And what if it loses the other gene and keeps the partner?
:::

Such pairs are common. The database REBASE listed more than 19,000 likely restriction enzymes by 2013, and more than 300 enzymes of type II were for sale [@loenen2014]. Among 2,145 sequenced genomes of bacteria and archaea, 53 in each hundred had a system of type I [@loenen2014b]. All these enzymes stand between bacteria and foreign DNA. None of them came into the world for our sake.
