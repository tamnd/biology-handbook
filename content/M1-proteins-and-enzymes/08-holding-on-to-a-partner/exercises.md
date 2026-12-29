---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:m1-08-bound-or-not {level=1 kind=context}
Which of these is binding in the sense of this chapter? Give a reason for each.

1. Oxygen sits on the iron of myoglobin and leaves again as oxygen.
2. Two amino acids join in a peptide bond, and a water molecule comes off.
3. A lentil protein holds a glucose molecule, and later the same glucose swims away.
4. Salt spreads in a glass of water.
:::

::: exercise exr:m1-08-penguin-and-whale {level=1 kind=computation}
At \qty{37}{°C} the myoglobin of king and emperor penguins is half full at about \qty{2.4}{mmHg}, and that of the melon-headed whale at \qty{4.85}{mmHg} [@wright2015].

1. How full is each at \qty{5}{mmHg}?
2. Which of the two lets go more easily when the oxygen in the muscle falls?
:::

::: exercise exr:m1-08-find-the-constant {level=1 kind=computation}
At \qty{12}{µmol/L} of free ligand, 80 percent of the pockets of a protein are full. (Made-up numbers.)

1. What is $K_\mathrm{d}$?
2. How much free ligand do you need for 90 percent?
:::

::: exercise exr:m1-08-three-clocks {level=1 kind=computation}
Three pairs lose their ligand with rate constants of \qty{7}{s^{-1}}, \qty{0.007}{s^{-1}} and \qty{7e-6}{s^{-1}}. (Made-up numbers.)

1. How long is the half-life of each?
2. How long is five half-lives of the slowest one? Can you test it in an afternoon?
:::

::: exercise exr:m1-08-factor-of-81 {level=2 kind=derivation}
Show for a protein with one pocket that the free ligand must rise by a factor of 81 to go from 10 to 90 percent full. Then find the factor from 20 to 80 percent. Why is $K_\mathrm{d}$ not in the answer?
:::

::: exercise exr:m1-08-set-b {level=2 kind=data}
Set B of the data folder `fad-binding` was measured with \qty{5}{µmol/L} of FAD and with another small molecule in the partner protein MnmE [@maresmejia2025]. Some of its means are in the table.

| Total MnmG (\unit{µmol/L}) | Light |
| --- | --- |
| 0.17 | 82.44 |
| 2.76 | 73.87 |
| 5.52 | 65.46 |
| 11.0 | 54.69 |
| 22.6 | 43.92 |
| 76.8 | 38.12 |

1. Where is the light half way between the first and the last row? Between which two rows does it lie?
2. Find the total protein at the half point from a drawing, and then $K_\mathrm{d}$.
3. In set B the pocket holds FAD more tightly than in set C of the lab. By which factor? Is FAD scarce enough here to forget the correction?
:::

::: exercise exr:m1-08-exact-or-short {level=2 kind=computation}
A tube holds \qty{2}{µmol/L} of a protein and \qty{10}{µmol/L} of its ligand. The dissociation constant is \qty{3}{µmol/L}. (Made-up numbers.)

1. What share of the protein is full by the short formula, with total ligand in the place of free ligand?
2. What share is it by the exact equation? Test your answer with the definition of $K_\mathrm{d}$.
3. Is the short formula good enough here, if your measurement has an error of five percent?
:::

::: exercise exr:m1-08-your-store {level=2 kind=estimation}
Suppose a person has \qty{28}{kg} of muscle, with \qty{10}{g} of myoglobin in each kilogram, and uses \qty{0.25}{L} of oxygen in a minute at rest. (The mass of muscle and the use of oxygen are round numbers for this problem.)

1. How many litres of oxygen can the myoglobin of this person hold? Use the result of @ex:m1-08-whale-store.
2. For how long would it last at rest?
3. In hard work the same muscles use about ten times as much. How long then? What is the myoglobin good for, if not as a store for a long dive?
:::

::: exercise exr:m1-08-lost-contact {level=2 kind=computation}
A protein holds a sugar with $K_\mathrm{d} = \qty{20}{µmol/L}$ at \qty{25}{°C}. One amino acid is changed, and the new value is \qty{2}{mmol/L}. (Made-up numbers.)

1. By how many kilojoules in a mole is the hold weaker?
2. The sugar in the changed protein leaves faster. The rate of arriving stays the same. By which factor does $k_\mathrm{off}$ change?
3. A friend concludes that the lost side chain made a hydrogen bond to the sugar. Is this safe?
:::

::: exercise exr:m1-08-design-a-control {level=2 kind=context}
You think that valine 68 of myoglobin helps to hold oxygen because it fills the space beside it. Plan an experiment. Say what you change, what you measure, which two controls you need, and which result would tell against your idea.
:::

::: exercise exr:m1-08-charge-of-the-ancestors {level=2 kind=data}
Mirceta and co-workers drew a line through the living mammals. Take the most myoglobin, in milligrams for each gram of muscle. Its logarithm (base ten) is $0.220$ times the net charge plus $0.511$. For two ancestors of the whales they calculated the charge from rebuilt sequences [@mirceta2013]. It is +1.1 for one that lived about 54 million years ago, and +3.7 for one about 36 million years ago.

1. How much myoglobin does the line give for each ancestor?
2. Which of the numbers in this problem are measured, and which come from a model?
3. What does this suggest about the diving of the two animals, and what does it not show?
:::

::: exercise exr:m1-08-two-for-one {level=3 kind=derivation}
Two ligands, L and M, fit into the same pocket, but never at the same time. The dissociation constants are $K_\mathrm{L}$ and $K_\mathrm{M}$.

1. Write the share of the pockets that hold L, in terms of $[\mathrm{L}]$, $[\mathrm{M}]$ and the two constants.
2. Show that the curve against $[\mathrm{L}]$ keeps its shape, and that its half point moves.
3. You know $K_\mathrm{L}$ and can see only L. How could you use this to measure $K_\mathrm{M}$ of a ligand that you cannot see?
:::

::: exercise exr:m1-08-plan-the-rack {level=3 kind=estimation}
You expect a dissociation constant near \qty{10}{pmol/L} and a rate of arriving near \qty{1e7}{L/(mol.s)}. (Made-up numbers.) Plan the measurement on one page: how long to wait, how much of the marked ligand, which concentrations of protein, and which two controls. Give a reason with a number for each.
:::

::: exercise exr:m1-08-watch-it-fill {level=3 kind=computation}
Take a sheet of paper with many rows or a spreadsheet. A pocket has $k_\mathrm{on}[\mathrm{L}] = \qty{0.02}{s^{-1}}$ and $k_\mathrm{off} = \qty{0.01}{s^{-1}}$. All pockets are empty at the start, and the free ligand stays the same.

1. In steps of five seconds, up to 300 seconds, calculate how many of 1,000 pockets fill and empty. Draw the share of full pockets.
2. At which share does it stop changing? Compare with the formula.
3. After which time is half of the final value reached? Which of the two rate constants, or which combination, gives it?
4. Do it again with a tenth of the ligand. Is balance reached sooner or later?
:::

::: exercise exr:m1-08-a-set-that-does-not-end {level=3 kind=data}
Open the data folder `fad-binding` and draw set A, where MnmG stands without its partner. The paper gives a dissociation constant of 74 ± 18 for it, in micromoles in a litre [@maes2025].

1. Does the light reach a flat end? What does that do to the half point?
2. Find the half point twice: once with the lowest measured light as the end, and once with an end three units lower. How far do the two values of $K_\mathrm{d}$ lie apart?
3. Write three sentences for a referee: what the set shows safely, what it does not show, and which tubes you would add.
:::
