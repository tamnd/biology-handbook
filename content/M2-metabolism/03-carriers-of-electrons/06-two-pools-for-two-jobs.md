---
title: Two pools for two jobs
---

$\mathrm{NAD^+}$ takes electrons from food. For that job it should be mostly empty. But a cell also builds. To make a fat out of small pieces, it must put electrons *into* carbon. For that job a carrier should be mostly full. One and the same pool cannot be mostly empty and mostly full at the same time. So there are two, with two molecules.

## One phosphate makes the difference

::: definition def:m2-03-nadph (NADPH) {lean="none: a term of biochemistry, not a statement of mathematics"}
**NADPH** is NADH with one phosphate group more, on carbon 2 of the sugar next to the adenine. Its empty form is $\mathrm{NADP^+}$. It takes and gives a hydride at the same place as NAD.
:::

An enzyme named NAD kinase puts this phosphate on, and takes it from ATP. No other way of making NADP is known, so every NADP started as a NAD [@lu2025].

@fig:m2-03-two-pools shows where the phosphate sits. It is far from the ring that carries the hydride, at the other end of the molecule. The ring does not feel it. The standard potentials of the two pairs are the same, $-0.32$ volts (@fig:m2-03-ladder).

::: figure fig:m2-03-two-pools {fig=m2-03-two-pools width=1 alt="Above: NADPH from end to end: the ring with a red hydrogen, a sugar, two phosphates, a second sugar with one more phosphate, marked, and adenine. Below: the ratio of empty to full on a logarithmic axis. NAD stands at 725; a bar for NADP goes from 0.001 to 0.015."}
(a) NADPH from end to end. The hydride rides at one end, on carbon 4. The extra phosphate, marked, sits at the other end. (b) Empty against full in the liquid of rat liver cells. NAD is kept mostly empty, NADP mostly full. The bar for NADP shows the measured span. Data from [@williamson1967; @veech1969].
:::

So why does the phosphate matter? It is a label. An enzyme does not hold only the ring. It holds the whole molecule, and its pocket has a place for this end too. If there are positive side chains in that place, the phosphate with its negative charges fits, and the enzyme works with NADP. If there is a negative side chain there, the phosphate is pushed away, and the enzyme works with NAD. In enzymes that use NAD, one position at this end of the pocket often holds a negative amino acid [@griffin2011].

The test of such an idea is to change the pocket.

::: evidence ev:m2-03-scrutton (Can you turn an NADP enzyme into an NAD enzyme?)
*Question.* Do a few side chains decide which of the two carriers an enzyme uses?

*Method.* Nigel Scrutton, Alan Berry and Richard Perham took glutathione reductase of the bacterium *Escherichia coli*, which works with NADPH. With computer models they picked a set of side chains in the pocket for NADP. Then they changed the gene and replaced these amino acids, one group after another [@scrutton1990].

*Control.* The natural enzyme, which prefers the carrier with the phosphate. The other substrate of the enzyme, oxidised glutathione, served as a check that the rest of the protein had not been spoiled.

*Result.* The changed enzyme had a marked preference for NAD. Its choice of the other substrate was the same as before.

*Rules out.* It rules out that the whole fold is needed to tell the two carriers apart. A few places in the pocket carry the difference.

*Open.* The rules that hold for this enzyme do not hold for each one. Other families read the label with other side chains [@griffin2011].
:::

::: check chk:m2-03-label-reader
You find a new enzyme. Its pocket has two arginines, side chains with a positive charge, close to where carbon 2 of the adenine sugar will lie. Which carrier do you expect? How would you test it in a tube, with light of 340 nanometres?
:::

## How far apart are the two pools?

Two years after the paper on NAD the laboratory of Krebs did the same for NADP. Robert Veech, Leonard Eggleston and Krebs used two enzymes of the liver that work with $\mathrm{NADP^+}$, and measured their other partners in frozen livers. The ratio of free $\mathrm{NADP^+}$ to free NADPH lay between 0.001 and 0.015. They write that this is about 100,000 times lower than the ratio for NAD in the same liquid [@veech1969].

::: example ex:m2-03-gap-between-pools (The gap in volts and in kilojoules)
*NADP.* Take a ratio of 0.01, in the span that they found. $\ln 0.01 = -4.61$. At 38 °C, $E' = -0.32 - 0.0134 \times 4.61 = -0.38$ volts.

*NAD.* From @ex:m2-03-potential-in-liver it is $-0.23$ volts.

*The gap.* 0.15 volts between two molecules with the same standard potential, dissolved in the same drop.

*In kilojoules.* $2F \times 0.15$ volts is 29 kilojoules for each mole of electron pairs. This is what the cell gains when it builds with NADPH and not with NADH.
:::

That gap would vanish if some enzyme passed hydrides freely from one pool to the other. In the liquid of the cell the label keeps the pools apart. Some partners, such as pyruvate, still react with both, through different enzymes. The road that fills most of the second pool is in Chapter 10, The other path for sugar, which also tells what NADPH is used for.

Is this a habit of rat livers? No. In *Escherichia coli* that grew on glucose, Bryson Bennett and co-workers measured the total amounts of all four [@bennett2009].

| Carrier | Amount in mmol/L |
| --- | --- |
| $\mathrm{NAD^+}$ | 2.6 |
| NADH | 0.083 |
| $\mathrm{NADP^+}$ | 0.0021 |
| NADPH | 0.12 |

NAD is about 31 to 1 empty. NADP is 57 to 1 full. So the bacterium too keeps the two pools apart. These are totals, bound and free together, so they do not compare number by number with the rat.
