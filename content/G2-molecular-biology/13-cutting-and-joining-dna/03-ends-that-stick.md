---
title: Ends that stick
---

Cut a ribbon straight across, and the two ends know nothing of each other. Cut it in a step, so that each end has a tongue, and you can lay the tongues together again. EcoRI cuts DNA in a step.

Look at @fig:g2-13-sticky-ends, panel a. On both strands the enzyme cuts between G and A. These two bonds do not lie opposite each other: four letters are between them. After the cut, each end has a single strand of four letters that hangs over, 5'-AATT-3'.

## The same tongue at each cut

In 1972 two groups found this out. Janet Mertz and Ronald Davis at Stanford saw that the ends made by EcoRI hold on to each other. With ligase, opened rings of SV40 closed again and still infected cells, so no letter was lost at the cut [@mertzdavis1972]. Joe Hedgpeth, Howard Goodman and Boyer in San Francisco read the letters: AATT [@hedgpeth1972].

The word AATT is itself a palindrome. So *each* end that EcoRI makes can pair with *each* other end that it makes, and the enzyme does not care where the DNA came from. A piece of a frog and a piece of a bacterium get the same tongue.

::: definition def:g2-13-sticky-end (Sticky end) {lean="none: a term of molecular biology"}
A **sticky end** is the end of a double-stranded DNA at which one strand is longer than the other by a few bases. It pairs with an end whose free bases are complementary. An end without such a step is *blunt*.
:::

The ends differ from enzyme to enzyme.

::: compare cmp:g2-13-three-ends (Three enzymes and their ends)
| | EcoRI | PstI | EcoRV |
| --- | --- | --- | --- |
| Site, one strand from 5' to 3' | GAATTC | CTGCAG | GATATC |
| Cut after letter | 1 | 5 | 3 |
| Free bases, from 5' to 3' | AATT | TGCA | none |
| Strand that hangs over | the one with the 5' end | the one with the 3' end | none |
| Kind of end | sticky | sticky | blunt |
| Pairs with | ends of EcoRI | ends of PstI | does not pair |
:::

## The hold is weak

Four pairs of A and T have together eight hydrogen bonds. At room temperature that is not much. Two such ends meet, hold for a moment and part again, over and over. If that were all, each joined DNA would fall apart at the next knock.

To make the join last, the backbone must be closed. At each end of the step, a 5' phosphate lies beside a 3' hydroxyl group, and the bond between them is missing. This is the same gap that is left between two [[okazaki-fragment|Okazaki fragments]], the short pieces in which one strand is copied (Chapter 3, Copying DNA). So the cell must have an enzyme that closes it. It was found in 1967. Martin Gellert found that an extract of *E. coli* closes rings of lambda DNA [@gellert1967]. Bernard Weiss and Charles Richardson found such an enzyme in cells infected by a phage [@weissrichardson1967].

::: definition def:g2-13-dna-ligase (DNA ligase) {lean="none: a term of molecular biology"}
**DNA ligase** is an enzyme that joins a 3' hydroxyl group and the 5' phosphate beside it into a phosphodiester bond. It uses the energy of a small molecule such as ATP. In a cell it closes the gaps that copying and repair leave.
:::

::: mechanism mech:g2-13-sticky-join (How two DNAs become one)
1. EcoRI cuts both DNAs at each GAATTC. All ends have the same free letters.
2. In the mixture, pieces from different DNAs meet. The free letters of one fit those of the other, since AATT pairs with AATT in the opposite direction.
3. The four pairs hold the two pieces together for a short time. A gap is left in each strand.
4. DNA ligase closes both gaps, and the join is as strong as the rest of the DNA. The site GAATTC is there again.

::: figure fig:g2-13-sticky-ends {fig=g2-13-sticky-ends width=1 alt="Four panels. Panel a: a grey double strand T C A G A A T T C T G A with a red stepped cut after the G of each strand. Panel b: the grey left piece, with the end T T A A hanging out below. An orange piece from another DNA comes from the right with A A T T hanging out above. Panel c: the two ends have paired, and each strand has an open gap in its line. Panel d: a teal enzyme sits on each gap, and the lines are closed."}
A grey DNA and an orange one, cut and joined. The dark line is the strand that you read from left to right. Look at the letters in (d): the join has the site of EcoRI again. This is a drawing and not to scale.
:::
:::

Step 4 has a use. What was joined at a site can be cut out again at the same site. Nothing is lost.

## A new kind of molecule

In the same year, and also at Stanford, David Jackson, Robert Symons and Paul Berg took another road to the same goal. They used no sticky ends of an enzyme. They made their own: one enzyme added a tail of one base to the 3' ends of the first DNA, and a tail of its partner base to the second. The tails paired, a polymerase filled the holes, and ligase closed the gaps. The result was a ring with the DNA of SV40 and, in it, a piece from a bacterium with some genes of lambda [@jackson1972].

No such molecule was known in nature. A virus of a monkey and a piece of a gut bacterium had become one text.

::: definition def:g2-13-recombinant-dna (Recombinant DNA) {lean="none: a term of molecular biology"}
**Recombinant DNA** is a DNA molecule that was joined in the laboratory from pieces of different sources.
:::

The word is close to an old one. In Volume G1 *recombinants* were offspring with a new mix of the alleles of their parents, made by crossing over between two like chromosomes. Here the pieces need not be alike at all, except for a few letters at the ends.

Chemistry has no taste. If you mix two DNAs, a grey end may meet an orange one, but it may as well meet a grey one, or the other end of its own piece.

::: example ex:g2-13-what-can-meet (What joins with what)
Cut a ring once with EcoRI, and add a foreign piece with an end of EcoRI on both sides. What can ligase make of them?

The opened ring can close again by itself. Two rings can join to one double ring. The foreign piece can close to a small ring. And the foreign piece can go into the ring, which is what you want. But it can go in in two ways, forward or backward, since both of its ends are the same. No enzyme tells you which.

:::

So a joined mixture is always a *mixture*. Somebody must find the right molecule among the wrong ones, and one molecule is far too little to see. The next section shows who does both of these jobs: a bacterium.

::: check chk:g2-13-fit
An end of BamHI hangs over with 5'-GATC-3'. An end of BglII also hangs over with 5'-GATC-3'. The sites are GGATCC and AGATCT, both cut after the first letter. Do the two ends pair? And does BamHI cut the joined site again?
:::

::: check chk:g2-13-why-ligase
Two pieces have paired at their sticky ends, and somebody forgets the ligase. You warm the tube to body temperature. What do you expect? And what if ligase has worked?
:::
