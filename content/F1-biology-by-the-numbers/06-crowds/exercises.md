---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Give every concentration, count and length with its unit, and ask of each answer: how does it compare with the width of a protein, a few nanometres, and with the dilute tube?

::: exercise exr:f1-06-concentration-ratio {level=1 kind=computation}
A chemist studies an enzyme at \qty{3}{g/L} in a tube. Inside a cell the macromolecules are at about \qty{300}{g/L}.

1. How many times more concentrated is the cell than the tube?
2. Is that a difference of about one, two, or three orders of magnitude?
:::

::: exercise exr:f1-06-true-false {level=1 kind=context}
For each statement, say whether it is true or false, and correct the false ones in one line.

1. The inside of a cell is dilute water with a few molecules floating in it.
2. By count, a cell is almost all water.
3. The large molecules fill about one part in a thousand of the cell volume.
4. Neighbouring proteins sit about one protein width apart.
:::

::: exercise exr:f1-06-count-protein {level=1 kind=computation}
Protein inside *E. coli* is at about \qty{200}{g/L}, and a bacterial protein averages \qty{30000}{g/mol}.

1. How many protein molecules are in one litre? Use the Avogadro constant, \qty{6.0e23}{1/mol}.
2. One *E. coli* cell is about \qty{1e-15}{L}. About how many proteins are in one cell?
:::

::: exercise exr:f1-06-room-share {level=1 kind=computation}
The macromolecules of a cell are at about \qty{300}{g/L}, and each gram of them, packed solid, takes about \qty{0.73}{mL}.

1. What share of the cell volume do they fill?
2. What share is left for water and small molecules?
:::

::: exercise exr:f1-06-name-effects {level=1 kind=context}
Crowding has two effects on the molecules of a cell, one that hinders and one that helps.

1. Name the effect that hinders, and say which molecules it hinders most.
2. Name the effect that helps, and give one example of a change it makes more ready.
:::

::: exercise exr:f1-06-spacing-from-count {level=2 kind=computation}
A crowded mixture holds \qty{1e22}{} molecules of one kind in a litre.

1. Find the volume of room for one molecule, in litres and in cubic nanometres. Recall that \qty{1}{L} is \qty{1e24}{nm^3}.
2. The edge of that box is the cube root of its volume. About how many nanometres is it?
3. If each molecule is about \qty{4}{nm} across, roughly how many molecule widths apart are they?
:::

::: exercise exr:f1-06-water-count {level=2 kind=computation}
A cell is about 70 percent water, so the water is about \qty{700}{g/L}. One mole of water is \qty{18}{g}.

1. How many water molecules are in one litre? Use \qty{6.0e23}{1/mol}.
2. Protein is at about \qty{200}{g/L} with a molar mass of \qty{30000}{g/mol}. How many water molecules surround each protein?
3. By count, which wins, and by about how much?
:::

::: exercise exr:f1-06-mean-free-path {level=2 kind=computation}
A protein moves through a crowd of number density \qty{4e24}{1/m^3}, sweeping a target area of about \qty{8e-17}{m^2}.

1. Find the mean free path, $\lambda = 1/(n\sigma)$, in metres and in nanometres.
2. A protein is about \qty{5}{nm} across. Does the protein get a clear run of even one protein width before it meets another molecule?
:::

::: exercise exr:f1-06-derive-spacing {level=2 kind=derivation}
Show, step by step, that if molecules are at a number density $n$ per unit volume, the mean spacing between them is $d = n^{-1/3}$.

1. Give each molecule an equal box. What is the volume of one box in terms of $n$?
2. The spacing is the edge of the box. Write it as a power of $n$.
3. A mixture has \qty{8e21}{} molecules in a litre. Use your result to find the spacing in nanometres.
:::

::: exercise exr:f1-06-marble-data {level=2 kind=data}
You measure an empty jar as \qty{500}{mL}. You fill it with marbles, then pour water into the gaps until the water reaches the top of the marbles, and you add \qty{180}{mL} of water.

1. What volume do the marbles fill?
2. What share of the jar do the marbles fill, and what share is the gaps?
3. The macromolecules of a cell fill about 0.26 of its volume. Is your jar of marbles more or less packed than the cell?
:::

::: exercise exr:f1-06-ribosome-spacing {level=2 kind=estimation}
One *E. coli* cell of \qty{1}{\micro m^3} holds about \qty{2e4}{} ribosomes.

1. Share the volume out equally and find the box for one ribosome, in cubic nanometres. Recall \qty{1}{\micro m^3} is \qty{1e9}{nm^3}.
2. The edge of that box is the cube root of its volume. About how far apart are the ribosomes?
3. A ribosome is about \qty{25}{nm} across. How many ribosome widths apart are they, and how does this compare with the proteins?
:::

::: exercise exr:f1-06-crowding-agent {level=2 kind=estimation}
A biologist wants a test tube to match the crowding of a cell, about \qty{300}{g/L} of macromolecule. The tube holds \qty{10}{mL}.

1. How many grams of an inert filler must be added to reach \qty{300}{g/L}, if the filler's own volume is small?
2. In one or two sentences, say why adding the filler can make a slow reaction in the tube run faster, pointing to @prin:f1-06-crowding.
:::

::: exercise exr:f1-06-both-true {level=2 kind=context}
A friend says "a cell is mostly water, so talk of crowding is overblown". Use the numbers of the chapter to answer.

1. In what sense is the friend right?
2. In what sense is the friend wrong?
3. Explain how a cell can be mostly water by count and a quarter full by volume at the same time.
:::

::: exercise exr:f1-06-diffusion-time {level=3 kind=estimation}
A protein crosses an *E. coli* cell, about \qty{1}{\micro m} wide, by a random walk. In clear water its diffusion coefficient is about \qty{80}{\micro m^2/s}; in the cell it is about \qty{8}{\micro m^2/s} (@ev:f1-06-diffusion). The time to wander a distance $L$ is about $t \approx L^2 / D$.

1. Estimate the crossing time in water and in the cell.
2. By what factor does the crowd slow the crossing?
3. Say in one or two sentences why a cell can still work quickly despite this slowing, pointing to how small molecules move.
:::

::: exercise exr:f1-06-two-sizes {level=3 kind=estimation}
In the home lab, a jar of equal marbles left about a third of its room as gaps. You now mix in small beads that fit in the gaps.

1. Predict whether the mixture leaves more or less free room than the marbles by themselves, and say why.
2. The cell holds molecules of many sizes, from tiny water to huge ribosomes. Using your answer, say why a mixture of sizes packs more tightly than one size, and what this means for the free room in a cell.
3. Describe how you would measure the change in free room with the jar, the water and the measuring jug.
:::

::: exercise exr:f1-06-packing-lab {level=3 kind=data}
Carry out @lab:f1-06-packing-a-jar and report your work.

1. Give the jar volume, and all three gap volumes you measured, not only their mean.
2. State the share the marbles fill as an honest range, from your lowest to your highest, with a middle value.
3. Compare your range with random close packing, about 0.64, and with the cell's 0.26. Name one thing that could have made your measured share too high or too low.
:::
