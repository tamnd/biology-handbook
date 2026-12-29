---
title: An inhibitor shaped like the halfway stage
---

A new HIV particle leaves an infected cell unfinished. Its proteins are still parts of one long chain, like stamps on a sheet. The virus carries the scissors with it, the protease of the opening plate. In 1988 Nancy Kohl and co-workers changed one amino acid in these scissors, aspartate 25 to asparagine. Cells with the changed genes still made particles. In these the long chain was uncut, and they could not infect any cell. Particles from the unchanged genes could [@kohl1988].

So here was an enzyme that the virus cannot do without. What should a blocker of it look like?

## Not like the substrate

To copy the substrate, a piece of protein chain, is a poor idea. An enzyme does not hold its substrate tightly. Section 1 had a first sign of this, when malonate was held 24 times better than succinate.

A reaction has to climb a hill, and on its top is the [[transition-state>|transition state]], a shape that lasts for less than a billionth of a second. Chapter 10, How enzymes speed up reactions, told that an enzyme makes the climb shorter by holding the top better than the foot. So the tightest grip of an enzyme is for a thing that is neither substrate nor product.

How tight? There is a simple relation. *The factor by which an enzyme speeds up a reaction is the factor by which it holds the transition state better than the substrate.*

::: example ex:m1-14-how-tight (How tight could a grip be, with made-up numbers)
An enzyme speeds up a reaction $10^{10}$ times, and it holds its substrate with a dissociation constant of $10^{-4}$ moles per litre. Then it would hold the transition state with $10^{-4}/10^{10} = 10^{-14}$ moles per litre.

No substrate comes near this. A stable molecule that had the shape and the charges of the top would share a part of this grip.
:::

Linus Pauling wrote the idea down in 1946: the active region of an enzyme fits the strained, activated molecule and not the substrate as it is [@pauling1946]. In 1969 Richard Wolfenden turned it into a recipe for inhibitors [@wolfenden1969].

::: definition def:m1-14-ts-analogue (Transition-state analogue) {lean="none: a name of a kind of molecule"}
A **transition-state analogue** is a stable molecule that resembles the transition state of a reaction, or an unstable stage near to it, more than it resembles the substrate.
:::

## One hydroxyl group in the right place

What does the halfway stage look like for this protease? A peptide bond is flat, and its carbon has three neighbours (@fig:m1-14-halfway-stage a). The enzyme has two aspartates side by side, one from each half. With their help a water molecule attacks the carbon. Now the carbon has four single bonds, two of them to hydroxyl groups (@fig:m1-14-halfway-stage b). It is a [[tetrahedral-intermediate|tetrahedral intermediate]]. Then the bond to the nitrogen breaks, and the chain is cut.

::: figure fig:m1-14-halfway-stage {fig=m1-14-halfway-stage width=1 alt="Three panels, each above the two aspartates 25. Panel a, blue: a peptide bond, flat, and a water molecule. Panel b, blue: the halfway stage; the carbon has four single bonds, two of them to O-H groups. Panel c, orange: indinavir; a carbon with one O-H group, and a carbon with two hydrogens in the place of the nitrogen."}
The two aspartates 25 with three guests. (a) The substrate and a water molecule. (b) The halfway stage. (c) The middle of indinavir, which has four single bonds from the start. The protein below is a sketch; R and R′ are the rest of each molecule.
:::

Now build something that looks like panel b and cannot go on. Take the carbon with four single bonds and give it one hydroxyl group. Put a carbon with two hydrogens in the place of the nitrogen. A carbon-carbon bond does not open when an aspartate offers a proton. The molecule fits the halfway stage and stays there (@fig:m1-14-halfway-stage c).

A soil bacterium had shown the way. It makes a small molecule that blocks pepsin, the enzyme of the stomach, which works with two aspartates too. In it is an odd amino acid, statine, with a hydroxyl group on such a carbon. In 1976 chemists compared two small pieces, one with statine and one with leucine, which has the same side chain and no such group. Pepsin of the pig held the piece with statine 600 times tighter [@marciniszyn1976b].

::: evidence ev:m1-14-hydroxyl (Does the hydroxyl group sit where the water would?)
*Question.* Does indinavir bind to the two aspartates with its hydroxyl group, as the idea of the halfway stage says?

*Method.* Grow crystals of the protease with indinavir and find the places of the atoms with X-rays. We took the places from the public entry 1HSG and calculated the distances again.

*Control.* Two oxygens joined by a hydrogen bond are most often 0.25 to 0.32 nm apart. An oxygen that sits 0.4 nm away is not joined by one.

*Result.* The oxygen of the hydroxyl group lies between the two aspartates 25. Its distances to their four oxygens are 0.26, 0.28, 0.29 and 0.30 nm. Above, one water molecule sits between two oxygens of indinavir and the tips of both flaps, with four distances from 0.27 to 0.31 nm [@chen1994].

*Rules out.* That indinavir only plugs the tunnel.

*Open.* X-rays do not show where the hydrogens are. Which aspartate has the proton has to come from other experiments.
:::

The inhibition constant of indinavir for the protease of HIV-1 is \qty{0.52}{nmol/L}, and it competes with the substrate [@dorsey1994]. A piece of protein that is used as a test substrate has a Michaelis constant of about \qty{130}{μmol/L} at \qty{37}{°C} and pH 5.0 [@maseko2019]. The two were not measured in one experiment. Still, the ratio of about 250,000 shows the difference between a look-alike of the foot and one of the top.

## From a grip to a life

Does a tight grip in a crystal help a person? A trial of 1997 asked this with 1,156 people with an advanced infection. Chance decided who got two older medicines and who got the same two and indinavir. AIDS or death came to 11 % in the first group and to 6 % in the second [@hammer1997]. The control group got the best that was known before.

Why three medicines at once? HIV copies its genes with many errors, so each person carries a crowd of slightly different viruses. A few of them have a protease that holds indinavir less well. With one medicine these few are the only ones that multiply, and soon they are the crowd. Now suppose that one virus in 10,000 escapes each medicine, and that the three escapes come by separate changes. Then only one in $10^{12}$ escapes all three.

A change that spoils the grip on indinavir often spoils the work of the enzyme as well, because both use the same place. One variant, with one exchanged and two extra amino acids near place 35, held indinavir about ten times less well in a test tube, and it cut its substrate 3.7 times less efficiently [@maseko2019].

The medicines of today are mostly other ones, against other enzymes of the virus too.

::: check chk:m1-14-one-more-hydroxyl
A chemist makes three molecules for a protease with two aspartates. In the middle, where the substrate has its peptide bond, the first has $\mathrm{{-}CH_2{-}CH_2{-}}$, the second $\mathrm{{-}CH(OH){-}CH_2{-}}$ and the third $\mathrm{{-}CO{-}NH{-}}$. Which one would you test first as an inhibitor, and what do you expect of the third?
:::
