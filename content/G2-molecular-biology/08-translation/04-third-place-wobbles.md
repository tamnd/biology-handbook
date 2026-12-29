---
title: The third place wobbles
---

Look at the alanine tRNA that Holley's group had read. Its anticodon is IGC. There is no I in the alphabet that you know. It stands for *inosine*, an A whose $\mathrm{NH_2}$ group was swapped for an oxygen after the RNA was made. And this one tRNA reads three codons for alanine: GCU, GCC and GCA. How can one letter pair with U, with C and with A?

## Two places hold tight, one has room

In 1966 Francis Crick looked at the table of the code and at such odd facts together [@crick1966]. In the table the first two letters of a codon do most of the work. For alanine they are GC, and any third letter will do. Where two codons share a meaning, such as UUU and UUC, the third letters are U and C, or A and G. Crick built models with wire and asked what would happen if the pair in the third place could shift a little.

Two of the pairs that he then found possible are in @fig:g2-08-wobble-pairs. In the usual pair of G with C both bases lie side by side with three hydrogen bonds. Slide the pyrimidine a little toward one side, and G and U make two hydrogen bonds. The backbone hardly moves.

::: figure fig:g2-08-wobble-pairs {fig=g2-08-wobble-pairs width=1 alt="Left: two measured base pairs from the same tRNA. The usual pair G3 with C70 has three hydrogen bonds. The pair G4 with U69 has two, and the U has slid sideways. The distances between the sugars are 1.07 and 1.05 nanometres. Right: a table of five rows. The first letter of an anticodon and the third letters of a codon that it reads: C reads G. A reads U. U reads A and G. G reads U and C. Inosine reads U, C and A."}
Left: a usual pair and a wobble pair, from entry 1EHZ [@shi2000]. Dashed lines are hydrogen bonds. Right: Crick's rules of 1966 [@crick1966].
:::

::: definition def:g2-08-wobble (Wobble pairing) {lean="none: a rule for contacts between bases"}
**Wobble pairing** is the looser pairing between the first base of the anticodon and the third base of the codon. There G can pair with U as well as with C, U with G as well as with A, and inosine with U, C or A.
:::

Say it in one breath with the ends marked: the 5' base of the anticodon sits on the 3' base of the codon, and that is where the pair may be loose. The other two pairs must be the usual ones. The ribosome holds these two tightly between parts of its own RNA, and it leaves the third more room [@ogle2001].

::: example ex:g2-08-gaa-reads (Which codons does the yeast tRNA for phenylalanine read?)
Its anticodon is 5'-GAA-3'. Find its codons.

The last base of the anticodon, A, pairs with the first of the codon: U. The middle base, A, pairs with U. The first base is G, so the third base of the codon can be C or U.

The codons are 5'-UUC-3' and 5'-UUU-3'. Both mean phenylalanine. One tRNA is enough for the two.
:::

## How few tRNAs are enough?

There are 61 codons for amino acids. If each needed its own tRNA, a cell would need 61 kinds. If one tRNA for each amino acid were enough, it would need 20. Crick's rules give a number between.

::: proposition prop:g2-08-thirty-one (Thirty-one anticodons) {lean="none: the count rests on rules of pairing that chemistry gives; the counting is done by hand in the text"}
Suppose that Crick's rules hold and that no tRNA may read a codon of another amino acid or a stop. Then a cell with the standard code needs at least 31 different tRNAs to read its 61 codons, and 31 are enough.
:::

::: proof
The last two bases of an anticodon fix the first two bases of its codons. So one tRNA reads only codons that share their first two letters, and we can count each such group by itself.

*Eight groups of four codons with one meaning* (alanine is one of them). No first base reads four letters, so one tRNA is not enough. Two are: one with G for U and C, one with U for A and G. That makes $8 \times 2 = 16$.

*Twelve groups of two codons.* Seven end in U or C: phenylalanine, tyrosine, histidine, asparagine, aspartic acid, cysteine and one part of serine. One tRNA with G reads both. Five end in A or G: glutamine, lysine, glutamic acid, one part of leucine and one part of arginine. One tRNA with U reads both. That makes 12.

*Three groups are left.* Isoleucine has AUU, AUC and AUA, and one tRNA with inosine reads all three. Methionine has AUG only, and tryptophan has UGG only. Each needs one tRNA, with C. That makes 3.

The groups hold $32 + 24 + 3 + 1 + 1 = 61$ codons, so none is missing. The sum is $16 + 12 + 3 = 31$.
:::

A cell needs one tRNA more. The methionine at the start of a chain comes on a tRNA of its own, which does not serve AUG inside a message. This gives 32.

Many cells have more kinds than 32. Your mitochondria have fewer. Their DNA has 16,569 pairs, and it holds genes for only 22 tRNAs [@anderson1981]. There one tRNA with U in the first place reads all four codons of a group. So the rules of 1966 are good rules for most ribosomes, and not a law. Changed letters in the first place make the pairing looser or stricter, and each kind of cell has its own set.

## What the loose place does

Because of the third place, a change of one letter in DNA often leaves the protein as it was. GCU to GCC is still alanine. Is this *why* the code is so? Nobody can go back and see. We can say that a code with this pattern softens many mutations. Chapter 9, Mutation in molecules, counts them.

And two codons for one amino acid are not always served alike. In *E. coli* some kinds of tRNA are plentiful and some are scarce. A codon with a scarce tRNA is read more slowly, as a rule [@varenne1984], and it is misread more often [@kramer2007]. The next section tells why.

::: check chk:g2-08-one-trna-for-met
AUG means methionine and AUA means isoleucine. A tRNA with the anticodon 5'-UAU-3' would read AUA. Why would it be a danger to the cell under Crick's rules?
:::

::: check chk:g2-08-arginine
Arginine has six codons: CGU, CGC, CGA, CGG, AGA and AGG. How many tRNAs does it need at least? Write anticodons for them, from 5' to 3'.
:::
