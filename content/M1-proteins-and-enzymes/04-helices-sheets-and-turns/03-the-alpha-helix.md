---
title: The alpha helix
---

Stretch a hair of a horse in front of an X-ray beam. On the film behind it dark spots appear. Each spot stands for something in the hair that comes back at a fixed distance. Before 1951 such pictures were known for hair and for other fibres, and nobody could say which shape of the chain makes them. Several people drew coils, with a whole number of residues in each turn and with bent peptide bonds [@eisenberg2003].

Pauling, Corey and Branson went another way. They made three demands on paper before they looked at the spots. First, each plate is flat and has the lengths of the small crystals. Second, each NH and each CO of the backbone takes part in a hydrogen bond. Third, all residues are alike, so the chain does the same thing at each alpha carbon.

## The same fold again and again

Walk one step forward and turn a little to the left, again and again, and you walk in a circle. Do it on a stair and you get a spiral stair. The third demand can give nothing else than a helix. The other two pick out which one. @fig:m1-04-helix-strip shows how the paper does it.

::: mechanism mech:m1-04-fold-a-helix (How equal folds make a helix)
1. Seven plates lie flat in a slanting row. Each has its CO above and its NH below. The CO of the last plate and the NH of the first are far apart, and no two plates are bonded.
2. Fold the first two creases by the same angle, about 100 degrees, in the same direction. The first plates turn to the back. Because the row slants, they also lie lower than the rest.
3. Fold the third crease. The three folds have turned the chain by about 300 degrees, and the first plate comes back to the front. Its oxygen now lies below the NH of the fourth plate, and a hydrogen bond closes the first turn.
4. Fold all creases. Each further plate finds the oxygen of the third plate before it already in place, right below. The row of plates has become a right-handed coil, and the bonds stand upright along it.

::: figure fig:m1-04-helix-strip {fig=m1-04-helix-strip width=1 alt="Four panels with the same strip of seven flat plates. Panel a: the strip is flat and climbs to the right. Panel b: the first two creases are folded, and the left end curls to the back. Panel c: three creases are folded, the end has made a full turn, and one dashed hydrogen bond joins the NH of the fourth plate to the oxygen of the first plate, which lies under it. Panel d: all creases are folded, and the strip is a right-handed tube."}
A strip of seven plates becomes a helix. Filled dots are nitrogen, open dots are oxygen, and the dashed lines are hydrogen bonds. This is a paper model and not a film of how a chain folds in water.
:::
:::

Count in residues now. The oxygen of plate 1 belongs to residue 1. The NH of plate 4 belongs to residue 5. So the rule of this helix is: the NH of each residue bonds to the CO of the residue four places before it.

::: definition def:m1-04-alpha-helix (Alpha helix) {lean="none: a shape of molecules, described by measured numbers"}
An **alpha helix** is a coil of the protein backbone in which the NH of each residue forms a hydrogen bond with the CO of the residue four places before it. In proteins it is right-handed and has about 3.6 residues in a turn.
:::

Right-handed means like a common screw or a corkscrew: when it turns clockwise, it goes away from you. @fig:m1-04-helix shows a true one, from GB1.

::: figure fig:m1-04-helix {fig=m1-04-helix width=1 alt="Two views of the same alpha helix. Left, from the side: a right-handed coil of 14 residues, from the amino end on the left to the carboxyl end on the right, with side chains pointing out and ten dashed hydrogen bonds that run along the helix. A brace marks one turn, 0.54 nanometres. Right, from the end: the backbone is a ring and the side chains, numbered 1 to 8, stand round it like the points of a star, about 100 degrees from each to the next."}
The helix of GB1, residues 23 to 36, drawn from its coordinates (entry 2QMT). Filled dots are nitrogen, open dots are oxygen, grey balls are the first atoms of the side chains. Left, ten hydrogen bonds run along the coil. Right, residues 24 to 31, numbered 1 to 8, seen from the end to which the chain runs.
:::

Look at three things in the picture. The hydrogen bonds run along the coil and not across it. All side chains point outward, like the needles on a twig. And the atoms of the backbone fill the inside, so that not even water has room there.

The backbone has other local shapes that come back, and we give them one name.

::: definition def:m1-04-secondary-structure (Secondary structure) {lean="none: a term of biology, not a statement of mathematics"}
The **secondary structure** of a protein is the local shape of its backbone, stretch by stretch: helix, strand or turn. The side chains and the way the stretches pack together do not belong to it.
:::

## Three numbers of the helix

Three numbers describe a helix. The *turn* is the angle from one residue to the next, about 100 degrees. The *rise* is the way along the axis for one residue, \qty{0.15}{nm}. The *pitch* is the way along the axis for one full turn. In words: the pitch is the number of residues in a turn times the rise.

::: example ex:m1-04-pitch (From one residue to one turn)
A full turn is 360 degrees, and each residue turns the chain by 100 degrees. So a turn has
$$ 360/100 = 3.6 $$
residues. Each of them adds 0.15 nm, so the pitch is $3.6 \times 0.15 = 0.54$ nanometres.

And how long is the helix of GB1? It has 14 residues and so 13 steps, which gives $13 \times 0.15 = 1.95$ nanometres. Measured on the coordinates, its two end alpha carbons are 1.96 nm apart. It makes $13/3.6 = 3.6$ turns.
:::

::: simulation sim:m1-04-helix (One residue, turned and moved) {sim=helix}
The program `helix` has the places of five atoms of one residue, measured on a helix of myoglobin [@vojtechovsky1999]. It turns them by 100 degrees and moves them by 0.15 nm along the axis, again and again. It writes the places of all atoms and the distances between them to `sims/M1/helix/out/`. With 3.6 residues in a turn the pitch is 0.54 nm, and 19 residues make 5 full turns and 2.7 nm. The O of residue $i$ is 0.291 nm from the N of residue $i + 4$, as in a hydrogen bond. No N further on along the chain is closer, apart from the next one, to which the carbon of this C=O group is bound.

*What it leaves out.* The side chains end at their first carbon, and there are no hydrogens and no water. The two ends are like the middle, and the helix does not bend. The program places atoms and calculates no energy, so it does not say why a chain takes this shape.

*What to change.* In the folder `sims`, run `go run ./M1/helix -perturn 4`. The pitch is 0.6 nm, and the hydrogen bond becomes 0.325 nm long. The bond from C to the next N shrinks from 0.133 to 0.109 nm, which no real chain allows. Then run it with `-residues 101` and work out the length before you look.
:::

The answer to your first prediction is in the example. The number in a turn need not be whole. Nothing in the bonds asks for it, because the NH of a residue meets a CO that is four places back and not one straight below. After 18 residues the helix has made 5 full turns and is back above its start.

How well do proteins keep to these numbers? In our ten proteins we took all helices of eight residues or more. They had a rise of 0.151 nm, a turn of 99 degrees, and 3.64 residues in a turn. The paper of 1951 said 0.147 nm and 3.69 [@pauling1951helix].

::: example ex:m1-04-count-bonds (Count the hydrogen bonds of a helix)
Take a helix of $n$ residues. Residue 5 is the first whose partner, residue 1, lies in the helix. From 5 to $n$ there are $n - 4$ residues. So the helix has $n - 4$ bonds of its own.

For GB1 this gives $14 - 4 = 10$, the ten dashed lines of @fig:m1-04-helix. Four NH groups at the front end and four CO groups at the rear end have no partner in the helix. They bond to water or to side chains. So a short helix gains less from its bonds for each residue than a long one.
:::

## Why right-handed?

The paper can be folded to the back or to the front. One way gives a right-handed coil and the other a left-handed one, with the same number of hydrogen bonds.

The side chains decide. In the right-handed helix each residue stands near $\phi = -60$, on the open half of the map. In the left-handed one it must stand near $+60$, where the side chain of an L amino acid is crowded (@sec:two-angles-for-each-residue). Pauling and co-workers saw that one hand should be better but did not say which. The drawing in their paper shows a left-handed helix, of D amino acids [@eisenberg2003]. In proteins only the right-handed one comes back in long stretches.

## How do we know? A horse hair, tilted

A model that is built on paper can be wrong in spite of all its bonds. The same paper of 1951 held a second helix, wider, with 5.1 residues in a turn. It obeys the three demands as well, and nobody has found it in a protein [@eisenberg2003]. So a test was needed that does not use the demands.

::: evidence ev:m1-04-horse-hair (Is there a step of 0.15 nm in hair?)
*Question.* In the model each residue rises by 0.15 nm. Then a hair must have something that comes back each 0.15 nm along its length. Does it?

*Method.* A repeat makes a spot only when the fibre stands at the right angle to the beam. For 0.15 nm this angle is about 31 degrees. In the usual pictures the hair stood upright. In the spring of 1951 Max Perutz read the paper and tilted a horse hair to the beam by this angle [@eisenberg2003; @perutz1951].

*Observation.* There is no second group of hairs, for it is one prediction and one look. The earlier pictures with an upright hair serve as a comparison: they show no spot at 0.15, as the geometry says. The prediction was printed first.

*Result.* A strong spot stood at 0.15 nm. Perutz then found the same spot in haemoglobin, a protein that is no fibre.

*Rules out.* All coils whose residues rise by another step. None of the older models had led anyone to look at this angle.

*Open.* The spot does not show the hydrogen bonds or the hand of the coil. And the old puzzle stayed: the hair repeats at 0.51 nm and the model at 0.54. Francis Crick solved it in the next years. In hair two helices wind round each other, so each one leans and looks shorter along the hair. Chapter 7, Strong fibres, tells that story.
:::

The helix does not need a hair or a whole protein round it. Susan Marqusee and co-workers made short chains of 16 residues, most of them alanine, with three or more lysines or glutamic acids so that they dissolve. In water these chains formed helices [@marqusee1989]. For a longer chain of 50 residues the heat of the change was measured: between 3.8 and 5.4 kJ for each mole of residues when the helix opens [@scholtz1991]. That is far less than the 33 kJ for a hydrogen bond that Pauling had written down. The difference is water: a chain that opens makes new hydrogen bonds to the water around it.

::: check chk:m1-04-which-partner
Residue 20 stands in the middle of a long alpha helix. To which residue does its NH bond, and which residue bonds to its CO?
:::

::: check chk:m1-04-how-many-turns
A helix is 3.0 nm long. How many residues has it, and how many turns?
:::
