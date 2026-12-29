---
title: One exact sequence
---

A hairdresser who makes curls that last breaks sulfur bridges in the hair, bends the hair, and closes the bridges again. Hair is full of them. Insulin has three, and it is a small molecule. Two cysteine side chains can give up their hydrogens and join, sulfur to sulfur. This is a [[disulfide-bond>|disulfide bond]], and Chapter 6, The sequence holds the fold, treats what it does for a protein. For Sanger it was the last problem, and the most slippery one.

## Which sulfur holds which?

By 1953 the order of both chains was known: 30 residues in B, and 21 in A [@sangerthompson1953]. Cysteine stands at four places in A and at two in B. So there are six sulfur atoms and three bridges. But which cysteine is joined to which?

The way to find out seems plain. Cut the *whole* insulin, with its bridges still closed. Look for pieces that hold two short chains and one bridge. Then break the bridge in this piece and read the two halves.

It went wrong at first. There were too many different pieces with a bridge, more than one structure could give. The bridges had moved. In a neutral or a basic solution, and in another way in strong acid, a disulfide bond can change partners with a neighbour [@ryle1955]. The way out was to find conditions in which this exchange is slow, or a substance that holds it back, and to test each with a known mixture.

::: pitfall pit:m1-03-the-method-makes-it (The method can make what you find)
A piece in the glass at the end need not have been in the protein at the start. Bridges change partners, an enzyme may join two ends, and hot acid destroys tryptophan and turns asparagine into aspartic acid. So the question for each method is: what does it do to a substance that I know?
:::

The answer came in 1955 [@ryle1955]. @fig:m1-03-insulin-chains shows it. Two bridges join the chains: A7 with B7, and A20 with B19. The third one, from A6 to A11, makes a loop inside the A chain. It was the first protein with all its links and bridges known.

::: figure fig:m1-03-insulin-chains {fig=m1-03-insulin-chains width=1 alt="The two chains of cattle insulin as rows of beads with one letter each. The A chain above has 21 beads, GIVEQCCASVCSLYQLENYCN. The B chain below has 30 beads, FVNQHLCGSHLVEALYLVCGERGFFYTPKA. Lines join A7 to B7 and A20 to B19, and an arch over the A chain joins A6 to A11. Oily residues, polar residues, positive ones with a plus sign and negative ones with a minus sign have different fills. A frame marks the residues A8 to A10 and B30, where the insulins of pig, sheep, cattle and people differ."}
The insulin of cattle: every residue and all three bridges. The frames mark the four places at which the insulins of four species differ. The drawing shows the order and not the shape in space.
:::

## Is there a pattern in it?

In the 1930s Max Bergmann and Carl Niemann had proposed that a protein repeats its residues at regular distances, one kind at each second place, another at each fourth place, and so on [@bergmannniemann1938]. Full hydrolysis would then have been enough to know a protein. Albert Charles Chibnall, in whose department Sanger worked, called this "the hypnotic power of numerology" [@garciasancho2010].

::: example ex:m1-03-look-for-a-beat (Look for a beat in the B chain)
The rule of regular distances makes a prediction, so test it. The B chain is

FVNQHLCGSH LVEALYLVCG ERGFFYTPKA

*Leucine* (L) stands at 6, 11, 15 and 17. The distances are 5, 4 and 2. *Phenylalanine* (F) stands at 1, 24 and 25, with distances 23 and 1. *Glycine* (G) stands at 8, 20 and 23, with distances 12 and 3.

A regular pattern would give equal distances for each kind. None of the three has them. The B chain keeps no beat.
:::

Sanger and Tuppy wrote in 1951 that their result did not show any simple regular arrangement [@sangertuppy1951b]. (There are proteins with a beat. Collagen in your skin has glycine at each third place. Chapter 7, Strong fibres, shows what this gives. But it is no law for all proteins.)

## What the sequence is

::: definition def:m1-03-primary-structure (Primary structure) {lean="none: a term of biochemistry"}
The **primary structure** of a protein is the order of the amino acid residues in each of its chains, from the amino end to the carboxyl end, together with the places of its disulfide bonds. The order by itself is called the *sequence*.
:::

::: principle prin:m1-03-exact-sequence (A protein has one exact sequence) {scope="proteins that cells make on ribosomes" evidence=ev:m1-03-one-order}
All molecules of one kind of protein from one source have the same sequence, and the sequence follows no simple rule of repetition.

*Exceptions.* A person can carry two forms of a gene and make two versions of a protein. The ribosome puts in a wrong residue now and then. And cells cut chains and change side chains after they are made, so that some molecules of one kind differ from others.
:::

How special is one sequence? There are 20 kinds of residue, so a chain of two has $20 \times 20 = 400$ possible orders. For 51 places the number is $20^{51}$, a number with 67 digits. No law of chemistry picks insulin out of them. So something must tell the cell which one to make. The answer lies in the gene, and Volume G2 tells how a gene spells a sequence.

How do the two chains find each other in the cell? They do not have to. The cell makes a single long chain, closes the bridges, and then cuts a piece out of the middle [@steiner1967]. The two chains of insulin are what is left.

## The same work, another sequence

Sanger's laboratory went on to the insulin of pigs and of sheep [@brown1955]. All three animals have 21 and 30 residues, and the same bridges. The only differences between them lie in the A chain, at three places side by side.

| Insulin from | A8 | A9 | A10 | B30 |
| --- | --- | --- | --- | --- |
| cattle | Ala | Ser | Val | Ala |
| sheep | Ala | Gly | Val | Ala |
| pig | Thr | Ser | Ile | Ala |
| human | Thr | Ser | Ile | Thr |

The table is from the entries of the four species in UniProt [@uniprotinsulincattle; @uniprotinsulinsheep; @uniprotinsulinpig; @uniprotinsulinhuman]. The other 47 places are the same in all four. So at these four places a change does little harm to the work of insulin. What about the 47? Either a change there would do harm, and animals with it left fewer offspring, or there has not been a change yet. Four species are not enough to tell the two apart. Chapter 16, Families of proteins, compares many sequences and gets further.

::: check chk:m1-03-count-differences
At how many places does the insulin of sheep differ from that of pigs? And from the human one?
:::
