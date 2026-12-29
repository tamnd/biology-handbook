---
title: When the band is in the wrong place
---

Baker's yeast can live on kitchen sugar, because it sends an enzyme out of the cell that cuts this sugar in two. The enzyme is called invertase. Its gene spells a chain of 60,600 g/mol [@uniprotsuc2yeast]. On an SDS gel the enzyme from outside the cell stands between 100,000 and 140,000, as a broad smear [@esmon1981]. Is the gel wrong, or the gene, or neither?

A gel measures how far a coated chain runs. The mass is a conclusion. It holds when the unknown takes its coat like the proteins of the ladder. @fig:f7-07-wrong-place shows five cases in which the band and the gene do not agree.

::: figure fig:f7-07-wrong-place {fig=f7-07-wrong-place width=1 alt="A pale gel with six lanes. The marks at the left are 150, 100, 75, 50, 25 and 15 thousand. In the other lanes a dashed orange line shows where the mass of the bare chain belongs. The protein with sugars is a broad smear from 100 to 140, with its line at 61. The protein with many acids has its band at 38 and its line at 26.5. The protein that is still folded stands below its line. The protein that lost an end stands below its line. The last band stands on its line and is drawn in two colours."}
Five bands that mislead. The dashed line marks the mass that the sequence gives. The first two cases use the values of two yeast proteins, and the other three are examples with made-up numbers.
:::

## Five causes, five tests

*Sugars.* About half of the mass of invertase is sugar, tied to the chain at many places [@trimblemaley1977]. The sugars make the molecule larger and take up no SDS. They also differ from copy to copy, and so the band is a smear.

::: evidence ev:f7-07-sugar-smear (Do the sugars make the smear?)
*Question.* Why does invertase from outside the yeast cell stand far too high and as a smear?

*Method.* Brent Esmon, Peter Novick and Randy Schekman took off the sugars with an enzyme that cuts them from the chain, and ran the protein again [@esmon1981].

*Control.* The same protein without this treatment, a smear from 100,000 to 140,000.

*Result.* One band at 61,000, close to the mass that the gene spells.

*Rules out.* That the smear was a mixture of different proteins, or a chain that broke.

*Open.* Which sugar sits at which place. A gel cannot tell.
:::

*Many acids.* SDS is negative, and a chain with many negative side chains pushes it away. Such a chain takes less coat and runs too slowly. This is the answer to the third prediction.

::: example ex:f7-07-acid-shift (An acidic yeast protein, predicted)
The light chain of yeast clathrin, Clc1, has 233 residues and a mass of 26,532 [@uniprotclc1yeast]. On gels it stands at 38,000. Of its residues, 64 are aspartate or glutamate.

*The share of acid* is $64/233 = 0.275$.

*A rule from measurement.* Guan and co-workers collected proteins with a share between 0.11 and 0.51. In their line the gel adds $276.5 \times 0.275 - 31.33 = 44.7$ for each residue [@guan2015].

*The predicted place* is $26532 + 233 \times 44.7 = 36900$.

*What to keep.* The gel shows 38,000, and the rule gives 36,900. So a band 40 percent too high is what this sequence should give. It is no sign of a wrong protein.
:::

*A protein that is not unfolded.* Some folds stand the soap when the sample is not heated. [[green-fluorescent-protein>|Green fluorescent protein]] is one. Left unheated, it keeps its fold and even glows in the gel, and it stands about 10,000 lower than the same protein after it was opened [@geertsma2008]. The test is to heat one half of the sample and to run both halves side by side.

*A lost end.* Broken cells set free enzymes that cut proteins. A chain of 102,000 that lost one end may stand at 78,000. Often the full band is there too, and weaker. The tests are fresh samples kept cold, a substance that stops such enzymes, and an [[antibody>]] against the other end of the chain (Chapter 13, Antibodies).

*Two proteins in one band.* An extract of yeast holds thousands of kinds of protein, and a gel has room for perhaps a hundred bands. So most bands in a full extract hold several proteins. This error is quiet, for the band stands exactly where it should.

| What happened | The band stands | A test |
| --- | --- | --- |
| sugars on the chain | too high, as a smear | take the sugars off |
| many acid side chains | too high, sharp | count the acids in the sequence, or weigh the protein (Chapter 14) |
| still folded | often too low | heat one half of the sample |
| an end is lost | too low | an antibody for each end |
| two proteins of one mass | in the right place | part them by something other than mass |

::: check chk:f7-07-too-high
A protein of 50,000 stands at 65,000 as one sharp band. After the enzyme that removes sugars it still stands at 65,000. Which cause drops out, and which one do you look at next?
:::

::: pitfall pit:f7-07-only-the-right-place (The right place says little)
"The band stands at the expected mass" is weak evidence for the name of a protein. Many other proteins have this mass too. The strong evidence is a lane from cells that lack the gene. There the band must be gone.
:::

## Away from the line and into the plane

The last test in the table asks for a second property. Which one is free of the first? Two chains of the same mass often differ in their acids and bases, and so in their [[isoelectric-point>]].

Volume M1 left you with a question: can a gel with a slope of pH sort proteins? Picture a strip that is acidic at one end and alkaline at the other. A protein at the acidic end is positive and is pulled towards the negative pole, into less acidic gel. On its way it loses plus charges. At its isoelectric point its net charge is zero, and it stops. If it drifts on by chance, it becomes negative and is pulled back. So each protein gathers at its own pH and stays there.

::: definition def:f7-07-isoelectric-focusing (Isoelectric focusing) {lean="none: a term of laboratory work"}
**Isoelectric focusing** pulls proteins through a slope of pH with an electric field, until each stops at the pH where its net charge is zero.
:::

Here no SDS is allowed, for its charges would hide those of the protein. In 1975 Patrick O'Farrell put the two ways one after the other. First came a thin gel with a slope of pH. He laid it along the top of an SDS gel and let the proteins run out of it, sorted by mass. From *E. coli* he counted 1,100 spots where one gel shows a few dozen bands [@ofarrell1975].

@fig:f7-07-second-dimension shows the idea. The two blue spots have one mass, and one SDS gel would have shown them as one band.

::: figure fig:f7-07-second-dimension {fig=f7-07-second-dimension width=1 alt="A strip with a slope of pH from 4 to 7 lies above a square gel. Arrows lead from the strip down into the gel. The gel holds about 130 spots of different size. At the left the masses 100, 50, 25 and 15 thousand are marked. Two blue spots stand at the same height, one near pH 4.8 and one near pH 6.3. Three orange spots of the same height stand in a row close together near pH 5.4, and the one at the right is the largest."}
Proteins sorted first by pH and then by mass, an example with made-up numbers and spots placed by lot. Blue: two proteins of one mass. Orange: one protein with none, one or two phosphate groups, from right to left.
:::

Look at the row of three orange spots. A phosphate group adds negative charge and hardly any mass. So a protein with one phosphate stands a small step to the acidic side, at the same height. A row of spots like pearls on a string is a hint of [[protein-phosphorylation>]]. The control is a second gel after an enzyme has taken the phosphates off. The row should then become one spot.

::: check chk:f7-07-row-of-spots
A protein makes four spots in a row at one height. After an enzyme that removes phosphate, one spot is left. Which one of the four, the most acidic or the least acidic?
:::
