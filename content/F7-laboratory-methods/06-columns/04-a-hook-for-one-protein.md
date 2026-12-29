---
title: A hook for one protein
---

A bare net in a lake brings up fish, weed and an old shoe. With one kind of bait, most of the lake does not care. Charge and size are like the net, for thousands of proteins of a cell share them. But few hold one certain small molecule in a pocket.

Volume M1 told how tightly a protein holds a partner, with a number, the [[dissociation-constant>]]. Now the partner is tied to a bead.

## The arm between bead and hook

In 1968 Pedro Cuatrecasas, Meir Wilchek and Christian Anfinsen fished for digestive enzymes in this way [@cuatrecasas1968]. One of them was chymotrypsin, an enzyme that cuts protein chains behind large rings. A piece of protein would be a bad bait, because the enzyme cuts it and lets go. So they took a small molecule that is the mirror image of a piece that the enzyme does cut. The enzyme takes it into its pocket and cannot cut it.

The next step decided the success. With the small molecule tied straight to the bead, the enzyme was held badly. The pocket lies inside the enzyme, and the bead stood in the way. With an arm of a few carbon atoms between bead and bait the enzyme stayed [@kasai2014].

::: definition def:f7-06-affinity (Affinity chromatography) {lean="none: a term of laboratory work"}
**Affinity chromatography** parts molecules on beads that carry a partner of one protein or of a small family of proteins. The bound partner is called the ligand, here the hook. The protein stays by its own binding site, and it leaves when that binding is ended.
:::

@fig:f7-06-hook shows the three acts of such a run.

::: mechanism mech:f7-06-hook (Load, wash, release)
1. *Load.* The whole mixture runs over the beads with little haste. The protein with the pocket finds the hooks and stays.
2. *Wash.* Clean buffer runs through. Proteins that were caught between the beads, or that hold weakly, leave now. The detector shows a tall first peak and then a flat line.
3. *Release.* Free hooks are added to the liquid. A protein that lets go for a moment meets a free hook before it finds a bound one, and the stream takes it along. A change of pH or of salt can also end the grip.

::: figure fig:f7-06-hook {fig=f7-06-hook width=1 alt="Three panels, each with a bead that has three arms with a small black hook at the end. Panel 1, load: green proteins with a pocket sit on two hooks, and grey lumps float past. Panel 2, wash: the grey lumps leave, and the green proteins stay. Panel 3, release: many free hooks are in the liquid, and one green protein leaves with a free hook in its pocket."}
A hook for one protein. The bead, the arms and the proteins are not drawn at one scale.
:::
:::

## How tight must the grip be?

A protein on such beads lets go, travels a little, and is caught again: the race with small stops once more. The share of the time that it spends in the liquid decides how fast it moves. From Volume M1: when free partners stand at the concentration $L$, the ratio of bound to free protein is $L/K_\mathrm{d}$. So the protein is free for the share $1/(1 + L/K_\mathrm{d})$ of its time. A protein that is free half of the time needs twice as much liquid to get through. In general it needs $1 + L/K_\mathrm{d}$ times as much as a protein that never stops.

::: example ex:f7-06-how-tight (Three grips on the same hooks, with made-up numbers)
A column carries hooks at 1 mmol/L that the protein can reach.

*A weak grip.* With $K_\mathrm{d} = \qty{10}{mmol/L}$ the factor is $1 + 1/10 = 1.1$. The protein leaves almost together with those that do not bind. The bait is useless.

*A middling grip.* With $K_\mathrm{d} = \qty{0.01}{mmol/L}$ the factor is $1 + 1/0.01 = 101$. While you wash with 20 volumes of the liquid in the column, the protein stays.

*A tight grip.* With $K_\mathrm{d} = \qty{1}{nmol/L}$, which is 0.000001 mmol/L, the factor is about 1,000,000. No washing takes it off. It must be made to let go.

*What to keep.* The number of hooks counts as much as the grip.
:::

The rival follows from the same rule. If free hooks fill most of the pockets, a protein seldom finds a bound one. Its grip on the beads looks weaker, although no bond has changed.

::: evidence ev:f7-06-hook-1968 (Is it the pocket that holds?)
*Question.* An enzyme stays on beads that carry a small molecule. Does its pocket hold the molecule, or does the protein stick to the bead in some other way?

*Method.* The three chemists ran chymotrypsin over the beads with the bait [@cuatrecasas1968].

*Control.* The same enzyme with its pocket blocked beforehand by a small group. It has the same size and nearly the same charge.

*Result.* The working enzyme stayed. The blocked one ran through.

*Rules out.* That the enzyme sticks by its charge or its surface in general. The blocked enzyme has these too.

*Open.* Whether *other* proteins of an extract also hold the bait.
:::

This is the control to look for in any paper with a hook. Either the protein loses its pocket, or the bead loses its hook. Without one of the two, the claim "it binds the ligand" has no support from the column.

We know the details of 1968 from later accounts, because the paper itself was not open to us. A review by Kenichi Kasai calls it the starting point of affinity chromatography [@kasai2014].

::: check chk:f7-06-which-control
A paper shows that protein P stays on beads with a dye and leaves with salt. The authors write: "P binds the dye in its active site." Name the control that is missing.
:::
