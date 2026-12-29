---
title: Why two methods disagree
---

Two groups take away the same part. One of them reports that the cells stop growing, and the other sees nothing. Both have worked with care, and both have controls. Here are two such cases, and neither has a winner.

## The case of MELK

MELK is a protein kinase, an enzyme that hangs phosphate groups on other proteins. There is much of it in cells that divide often, and so in many tumours. In 2014 Yubao Wang and co-workers turned it down with small RNAs in cultured cells from a kind of breast cancer. The cells grew badly. The authors concluded that these cells need MELK [@wang2014melk]. By 2018 more than thirty articles had named MELK as a possible point of attack for a drug [@settleman2018].

In 2017 Ann Lin and co-workers took the gene out with Cas9. They used seven guides against MELK and three guides against a place that does no harm, each in three lines of cells. In one line the cells with the harmless guides doubled in 16.9 hours, and those with the MELK guides in 16.8 hours. Their positive controls were guides against genes for the copying of DNA, and these cells became rare in the culture. A drug that was made against MELK still stopped the cells that had no MELK. So the drug must hit something else as well [@lin2017].

How can the small RNAs of 2014 and the cuts of 2017 both be right? In the same year a third group asked the small RNAs themselves, and @fig:f7-12-hairpin-test shows its test.

::: evidence ev:f7-12-hairpins-without-target (Small RNAs with no target left)
*Question.* Do the small RNAs against MELK slow the cells because MELK is lost?

*Method.* Hai-Tsang Huang and co-workers took a line of breast cancer cells and a daughter line without the gene of MELK. They gave both the same small RNAs against MELK.

*Control.* A small RNA that fits no gene, and the daughter line, in which there is no MELK to lose.

*Result.* The small RNAs slowed the cells without MELK nearly as much as the others.

*Rules out.* That the loss of MELK explains this slowing in these cells.

*Open.* What the small RNAs hit in place of it. The authors call it a surprise that three different ones do the same [@huang2017].
:::

::: figure fig:f7-12-hairpin-test {fig=f7-12-hairpin-test width=1 alt="Four drawn dishes in two rows. Above, cells with MELK: with a small RNA that fits nothing the dish is full, with one against MELK it is sparse. Below, cells without the gene of MELK: with the RNA that fits nothing the dish is full, and with the RNA against MELK it is sparse too. A note says: no target here, so the slowing has another cause."}
The test of a tool in cells without its target. The dishes are drawn after the result of Huang and co-workers and are not a photograph.
:::

You can use this control anywhere. *If the target is not there, the tool must do nothing.*

Lin's group came back in 2018 with more lines from which the gene was gone. Christopher Giuliano and co-workers found that they grew like the others, in dishes, under stress and in mice. They also gave a reason for the old suspicion. The amount of MELK goes with cell division. A tumour that grows fast has more of it, as a wet street has more puddles [@giuliano2018].

Is the case closed? The first group answered in the same year. Wang and co-workers showed that the number of cells in the dish matters. When many cells were seeded and measured after a few days, the loss of MELK did little. When few cells were seeded, so that each had to found a colony, the loss cost about 80 percent of the growth in ten days. They saw it with small RNAs and with Cas9 [@wang2018melk].

But Giuliano and co-workers had also seeded few cells, and their lines without MELK grew colonies like the others. One difference between the two is time. Giuliano's lines each came from a single cell that had lived and divided for weeks without the gene. Wang's cells were a mixture, looked at some days after the cut. In those weeks a line can get used to the loss, or the few cells that bear it are the ones that remain. Nobody can tell you yet which it is. This much stands: in common culture these cells grow without MELK, and the drug has another target. What happens when single cells must found a colony is still argued about.

All this is about cells in dishes. It says nothing about treatment.

## The case of the zebrafish

The zebrafish, *Danio rerio*, lies as a clear egg in a dish, and you can watch its blood vessels grow. For years its genes were turned down with *morpholinos*. A morpholino is a short chain that resembles DNA and that the cell cannot break down. It sits on a messenger and blocks it. Then came cuts, and with them real mutants.

Fatma Kok and co-workers made mutants of 24 genes. For ten of them, the mutants did not show what the blocked messengers had shown. They also compared older results with a large public collection of mutants, and about 80 percent of the faults seen with morpholinos were not seen there. In one gene the place where the morpholino sits was gone, and the morpholino caused the same fault nonetheless [@kok2015]. That is the control of the MELK case again: no target, and still an effect.

So all the old results were wrong? In the same year came an answer that few had expected.

::: evidence ev:f7-12-egfl7 (Fish that make up for a lost gene)
*Question.* Why do fish with a mutated gene egfl7 look healthy, when a morpholino against the same gene spoils their blood vessels?

*Method.* Andrea Rossi and co-workers put the morpholino into mutants as well. Then they compared the proteins and messengers of mutants and of fish with the blocked messenger.

*Control.* The same morpholino in fish with the normal gene.

*Result.* The mutants were less sensitive to the morpholino. In the mutants other genes, related in their work, were turned up. In fish with the blocked messenger they were not.

*Rules out.* That side effects of the morpholino explain the whole difference in this case.

*Open.* In how many genes this happens [@rossi2015]. (Read as an abstract only.)
:::

A healthy mutant can thus be a fish that has *made up* for its loss. Four years later the same laboratory found a trigger (@fig:f7-12-making-up).

::: mechanism mech:f7-12-making-up (How a cell makes up for a broken gene)
1. In a normal fish the gene is copied into a messenger, and the protein is made. The gene of a relative is copied little.
2. A morpholino sits on the messenger. No protein is made. The messenger is whole, and the relative stays as it was.
3. In a mutant the messenger carries a fault. The cell notices it and breaks the messenger down. As a result of this break-down, the gene of the relative is copied more, and its protein does part of the work.

::: figure fig:f7-12-making-up {fig=f7-12-making-up width=1 alt="Three panels with a gene and its relative. Panel a: the gene gives a messenger and a protein, the relative gives little. Panel b: an orange clip sits on the messenger, there is no protein, and the relative gives little. Panel c: the gene has a fault, its messenger is in pieces, an arrow leads to the relative, and the relative gives much protein."}
Three fish and one gene. (a) Normal. (b) The messenger is blocked. (c) The gene is broken, the faulty messenger is broken down, and a related gene is turned up.
:::
:::

The test was a third kind of mutant. When the gene was changed so that no messenger was made at all, there was nothing to break down. The related genes stayed low, and these fish had the *stronger* faults [@elbrolosy2019]. So two knockouts of one gene can differ. That is worth a second look at the word "knockout" in any paper.

What is still open is the share of each cause. For a given gene, a gap between morpholino and mutant can come from a wrong target, from making up, or from both. It has to be tested gene by gene.

## Six reasons and six tests

| Why the two methods disagree | Which one misleads | What tests it |
| --- | --- | --- |
| the tool hits something else | either | the tool in cells without the target; a second word |
| a rest of the protein is enough | the knockdown | measure what is left, on the same day |
| other genes make up for the loss | the knockout | the knockdown tool in the knockout; look at the relatives |
| only cells that bear the loss are left | the knockout | several lines, and a fresh mixture of cells |
| the mother packed some product into the egg | the knockout | young from a mother without the gene |
| the two asked different questions | neither | the same cells, the same number, the same days |

Read the second column. The word "knockout" sounds final, and it misleads in three rows of the six. The best reports use both methods, and when these disagree they ask which row of the table it is.

::: check chk:f7-12-no-target
A drug is said to stop yeast by blocking protein T. A strain without the gene of T grows well, and the drug stops it as well. What do you conclude about the drug, and what about T?
:::

::: check chk:f7-12-which-row
Fish with a mutation in gene S look healthy at one day of age and fall ill at five days. Fish with a morpholino against S are ill on day one. Which rows of the table could explain it?
:::
