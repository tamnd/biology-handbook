---
title: The small ones come last
---

Pearls of tapioca lie in a glass of coloured water, and the dye creeps in to their middle. Now put a few peas in the glass. The peas stay outside. The same glass has less room for the peas than for the dye.

A column for size is packed with such pearls. They are made of a net of long sugar chains or of a plastic, soft and full of water, with pores a few millionths of a millimetre wide. The beads offer room, and that is all.

## Room for the small, no room for the large

Follow three proteins in @fig:f7-06-pores-and-line. The large one fits into the widest pore only, the middle one into two of the three pores, and the small one into all of them. Inside a pore the liquid stands still. A molecule in it rests while the stream goes by outside, and then it wanders out again.

So the small protein has many places to rest in, and the large one has few. The largest comes out *first*, and the smallest comes out *last*.

Many people fall into a trap here. A sieve in the kitchen holds back the large lumps, and in a gel under voltage the small pieces also run ahead (Chapter 7, Gels). There the holes stand *in the way*. In this column the holes lie *beside* the way. A hole that a molecule can enter costs it time.

::: figure fig:f7-06-pores-and-line {fig=f7-06-pores-and-line width=1 alt="Panel a, the skin of a bead with three pores. A large blue ball enters only the widest pore, a middle green ball two pores, and a small red brown one all three. A scale bar shows 5 nanometres. Panel b, elution volume against mass on a scale of tens. Five points lie near a falling straight line. A dashed line leads from 11.5 millilitres to the line and down to a mass between 20000 and 30000."}
(a) Pores of three widths, with three proteins as balls at one scale. The widths of the pores are chosen by us. (b) Elution volume and mass of five known proteins on one kind of column, read from the maker's chromatogram. The three coloured points are the three balls. The dashed line reads an unknown protein.
:::

::: definition def:f7-06-size-exclusion (Size exclusion chromatography) {lean="none: a term of laboratory work"}
**Size exclusion chromatography** parts molecules by the room that they find in the pores of the beads. Large molecules are shut out of most pores and leave first. Small ones enter more pores and leave later. It is also called gel filtration.
:::

Jerker Porath and Per Flodin published the method in 1959 with beads of dextran, a sugar chain made by bacteria [@porath1959]. It is mild, because the liquid stays the same from start to end and nothing has to be torn off.

## From a volume to a mass

Peter Andrews turned the method into a kind of balance. In 1964 he ran proteins of known mass over a column of such beads and drew the elution volume against the logarithm of the mass [@andrews1964]. The points lay close to a line. A year later he had a range from 3,500 to 820,000, and most round proteins without much sugar fell on one smooth curve [@andrews1965].

Why the logarithm? Look at the numbers of a maker for one kind of column, with beads for small proteins [@cytivagelcal].

| Known protein | Mass (g/mol) | Elution volume (mL) |
| --- | --- | --- |
| aprotinin | 6,500 | 15.36 |
| ribonuclease A | 13,700 | 12.90 |
| carbonic anhydrase | 29,000 | 10.86 |
| ovalbumin | 43,000 | 9.43 |
| ovotransferrin | 75,000 | 8.45 |

Twice the mass, from 6,500 to 13,700, moves the peak forward by about 2.5 mL. Twice again, to 29,000, moves it by about 2.0 mL. Equal *factors* in mass give roughly equal *steps* in volume, and a logarithm turns factors into steps. The line through the five points is

$$V = 40.44 - 6.623 \log_{10} M$$

with $V$ in mL and $M$ in g/mol. The rule comes from experience. It ends at both sides: all molecules too large for every pore leave at one volume, and so do all that fit into each of them.

::: example ex:f7-06-read-back (Read a mass from the line)
An unknown protein leaves this column at 11.5 mL.

*Turn the line round.* We need $\log_{10} M = (40.44 - 11.5)/6.623 = 4.370$. The mass is $10^{4.370} = 23400$ g/mol.

*How sure is this?* The five known points miss the line by about 0.3 mL. Only five points carry the line, and the new point has its own miss. With both, a 95 percent interval runs from about 17,000 to 33,000 g/mol. Chapter 1, From sample to number, tells how such an interval is made.

*What to keep.* The column says "between 17,000 and 33,000". It does not say "23,400".
:::

Even such a wide interval answers some questions. Is the protein in one piece or in fours? Did it clump? For an exact mass there are other tools (Chapter 14, Weighing).

::: check chk:f7-06-read-back-two
Use the line. At which volume do you expect green fluorescent protein, with $\log_{10} M = 4.430$? Compare with the opening of the chapter.
:::

## Size is not mass

The line hides an assumption. The five known proteins are all fairly round and tightly folded. But a pore does not weigh. What counts is how much room a tumbling molecule needs.

A long thin protein sweeps a wide ball around itself as it tumbles. It finds few pores, leaves early, and looks heavier than it is. A stretched protein can easily leave at a place that belongs to twice its mass [@erickson2009]. Fibrinogen of the blood has a mass of 387,000 and is long. Thyroglobulin has 606,000 and is compact. Yet fibrinogen acts as the larger ball, with a radius of 10.7 nm against 8.5 nm. Andrews had also found fibrinogen and some proteins with much sugar off the curve [@andrews1965].

So the exact sentence is: "The protein leaves where a round protein of 23,000 would leave." A peak that is too early may mean a pair, a clump, or a long shape.

::: evidence ev:f7-06-ring-of-six (One chain or a ring?)
*Question.* Does Hsp104 of baker's yeast, protein X of this volume, work as one chain or as several together?

*Method.* Dawn Parsell, Anthony Kowal and Susan Lindquist purified the protein and ran it over a size column, with and without a nucleotide such as ATP in the liquid. They also tied neighbouring chains to each other and looked at the particles with electrons [@parsell1994].

*Control.* The same protein without the nucleotide.

*Result.* With the nucleotide the protein left the column as a much larger particle. The tied chains agreed with six, and the pictures showed a ring.

*Rules out.* That a long shape by itself explains the early peak.

*Open.* How many rings and single chains stand side by side in a living cell.
:::

One chain of Hsp104 has a mass of 102,000 g/mol, so six have 612,000. A gel with soap breaks the ring and shows 102,000. The size column shows the ring. Both are right, for they answer different questions.

What should a reader ask to see? First the known proteins, run on the same column in the same buffer. Then a molecule too large for every pore, such as the blue dextran of the opening, which marks the volume of the stream between the beads. And last, how much liquid carried the sample. A size column holds nothing back, so a sample of 2 mL cannot leave as a peak of 1 mL.

::: check chk:f7-06-early-peak
A protein has a mass of 30,000 from its sequence. On the size column it leaves where a round protein of 60,000 would leave. Name two explanations, and one experiment that parts them.
:::
