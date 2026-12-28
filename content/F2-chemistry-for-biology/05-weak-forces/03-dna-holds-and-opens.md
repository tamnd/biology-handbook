---
title: DNA holds and opens
---

Now take the hydrogen bond to the molecule that opened the chapter. DNA is two long strands wound round each other. Along each strand sits a row of bases, of four kinds: adenine, thymine, guanine and cytosine, written A, T, G and C. The two strands are held face to face, base against base, by hydrogen bonds. This is the pairing that Watson and Crick found in 1953, and it explains how DNA both holds and opens [@watson1953].

The bases do not pair at random. A always faces T, and G always faces C. @fig:f2-05-base-pairs shows why, and it shows the point of the whole chapter in one picture. An A-T pair is joined by two hydrogen bonds. A G-C pair is joined by three.

::: figure fig:f2-05-base-pairs {fig=f2-05-base-pairs width=0.95 alt="Two base pairs drawn as flat shapes. On the left, adenine faces thymine, joined across the middle by two dotted lines, each a hydrogen bond. On the right, guanine faces cytosine, joined by three dotted lines. The donor and acceptor atoms at the ends of each dotted line are marked as nitrogen or oxygen. A label notes two bonds for A to T and three bonds for G to C."}
The two base pairs of DNA. Adenine pairs with thymine across two hydrogen bonds. Guanine pairs with cytosine across three. Each dotted line runs between a nitrogen or oxygen that gives a hydrogen and one that accepts it. Three bonds hold more firmly than two, and this small difference sets how hard a stretch of DNA is to pull apart.
:::

Count the bonds along a whole strand and the puzzle resolves. A short gene of a thousand base pairs is held by more than two thousand hydrogen bonds. No single one is strong. Each is worth only a few times the thermal jostle, so on its own it opens and closes all the time. But to part the two strands over a long stretch, many must let go at once, and that is rare at body heat. So the ladder holds. Yet a cell does not need to melt the whole thread. A protein that reads a gene pulls open a few base pairs at a time, breaking a handful of weak bonds in a moving bubble, and lets them close again behind it. Many weak bonds give exactly this: a firm hold along the whole length, and an easy local opening wherever the cell puts a protein to work. A row of strong bonds could never be opened this way.

This also answers the first Predict question. A strand rich in G and C is held by three bonds per pair; a strand rich in A and T by only two. So a run of G and C is harder to pull apart, and needs a higher temperature to melt.

::: evidence ev:f2-05-gc-melting (More G and C, higher melting heat)
*Question.* Does the heat needed to melt DNA depend on how much of it is G and C?

*Method.* Doty and Marmur took DNA from many species, with the G-and-C fraction running from about a third to three-quarters. They warmed each sample and read the temperature at which its two strands part [@doty1960; @marmur1962].

*Observation.* No one species can serve as a control, because each has its own fixed base make-up. Instead each measured melting temperature is read against the measured G-and-C fraction, across the whole set of species.

*Result.* The melting temperature rises in step with the G-and-C fraction. @fig:f2-05-melting-curve plots two such curves. Across the usual range, each extra tenth of the bases being G and C raises the melting temperature by about \qty{4}{°C}.

*Rules out.* It rules out the idea that every base pair holds with the same strength. The third hydrogen bond of the G-C pair makes it the firmer pair.

*Open.* The melting temperature also shifts with the salt in the water, through the screening of charge that @sec:charge describes, so a melting temperature is quoted together with its salt.
:::

::: figure fig:f2-05-melting-curve {fig=f2-05-melting-curve width=0.8 alt="A graph. The horizontal axis is temperature in degrees Celsius from about 60 to 100. The vertical axis is the relative ultraviolet light absorbed, from 1.0 to about 1.4. Two S-shaped curves rise from a low flat part to a high flat part. The left curve, labelled lower in G and C, rises earlier. The right curve, labelled higher in G and C, rises later. A dotted line marks the midpoint of each rise as its melting temperature."}
Melting curves of two DNA samples. As the tube warms, each sample stays closed until a narrow band of temperature, then the strands part and the light absorbed jumps by about two-fifths. The midpoint of the rise is the melting temperature. The sample richer in G and C melts at the higher temperature [@doty1960; @marmur1962].
:::

## A real structure: the Drew dodecamer

The base pairs in @fig:f2-05-base-pairs are drawn flat, for clarity. A real DNA molecule is a twisted helix, and its atoms have been measured. @fig:f2-05-dna-1bna shows a short piece whose every atom is known: the dodecamer CGCGAATTCGCG, solved by Drew and co-workers and stored as entry 1BNA in the Protein Data Bank [@drew1981]. The two strands wind round a common axis, and the base pairs stack flat inside, one above the next, like the steps of a spiral stair.

::: figure fig:f2-05-dna-1bna {fig=f2-05-dna-1bna width=0.85 alt="A DNA double helix drawn from the measured atom positions of Protein Data Bank entry 1BNA. Two backbone ribbons wind round each other in a right-handed spiral. Between them, flat base pairs stack one above another. The sequence C G C G A A T T C G C G is marked beside the helix, one letter at the height of each base pair, and a bracket marks the stacked base pairs. The ends of the two strands are marked five prime and three prime, and the strands run in opposite directions."}
The Drew dodecamer, Protein Data Bank entry 1BNA [@drew1981]. The two sugar-phosphate backbones wind round each other, and the base pairs stack inside. The helix shape here is built from the measured atom positions, not drawn by hand. The next lab uses those same positions to measure the hydrogen bonds themselves.
:::

Because every atom position in 1BNA is known, you can measure the hydrogen bonds directly. A hydrogen bond is measured as the distance between the heavy atoms at its two ends, the donor nitrogen or oxygen and the acceptor. The lab below does this for all the base pairs in 1BNA.

::: lab lab:f2-05-measure-dna {kind=data data=dna-h-bonds alt="A strip chart of 32 hydrogen-bond lengths measured in Protein Data Bank entry 1BNA, grouped by bond type, nitrogen to nitrogen and nitrogen to oxygen, with most lengths clustered near 0.28 nanometres."}
Measure the hydrogen bonds that hold DNA, using a real structure.

The data set lists the length of every Watson-Crick hydrogen bond in the twelve base pairs of 1BNA: 32 bonds in all. Each is the distance between the donor and acceptor heavy atoms, taken from the measured atom positions in the Protein Data Bank file [@drew1981].

1. The sequence is CGCGAATTCGCG. Count the G-C pairs and the A-T pairs. Using two bonds per A-T pair and three per G-C pair, work out how many hydrogen bonds there should be, and check it against the 32 in the data.
2. Find the mean bond length. Is it close to the \qty{0.28}{nm} quoted for a hydrogen bond earlier in the chapter?
3. The lengths run from about \qty{0.26}{nm} to about \qty{0.33}{nm}. This spread is real, not error. Why would you expect the bonds in a crowded, twisted molecule to vary a little in length, rather than all being the same?
:::

@fig:f2-05-hbond-distances shows the measured lengths. They cluster tightly near \qty{0.28}{nm}, the distance quoted for a hydrogen bond at the start of the chapter. The measurement agrees with the number, and it comes from a real molecule, not from a drawing.

::: figure fig:f2-05-hbond-distances {fig=f2-05-hbond-distances width=0.8 alt="A dot plot of 32 hydrogen-bond lengths measured in entry 1BNA. The horizontal axis is length in nanometres from 0.25 to 0.34. The dots are split into two rows by bond type: nitrogen to nitrogen, and nitrogen to oxygen. Both rows cluster near 0.28 nanometres. A vertical line marks the mean at about 0.28 nanometres."}
The 32 Watson-Crick hydrogen-bond lengths measured in entry 1BNA, split by the two atoms at each end. Most sit near \qty{0.28}{nm}. The spread, from about \qty{0.26}{nm} to \qty{0.33}{nm}, is the real variation in a twisted, crowded molecule [@drew1981].
:::

::: check chk:f2-05-count-bonds
A stretch of DNA is 60 percent G and C and 40 percent A and T. A second stretch of the same length is 40 percent G and C and 60 percent A and T. Without any numbers for bond strength, say which stretch has more hydrogen bonds per base pair on average, and so which melts at the higher temperature.
:::

::: check chk:f2-05-local-open
A protein that copies DNA opens only a few base pairs at a time and lets them close behind it. Explain why a molecule held by many weak bonds allows this, but a molecule held by a few strong bonds would not.
:::
