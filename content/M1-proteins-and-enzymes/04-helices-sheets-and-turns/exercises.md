---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so. Take 0.15 nm for the rise of a helix, 0.34 nm for that of a strand, and 3.6 residues for a turn.

::: exercise exr:m1-04-which-bond-turns {level=1 kind=context}
A piece of backbone runs N, $\mathrm{C_\alpha}$, C, N, $\mathrm{C_\alpha}$. Name each of the four bonds and say whether it turns easily. For each that turns, name the angle.
:::

::: exercise exr:m1-04-a-helix-of-24 {level=1 kind=computation}
An alpha helix has 24 residues. How long is it, how many turns has it, and how many hydrogen bonds of its own?
:::

::: exercise exr:m1-04-points-on-the-map {level=1 kind=context}
Four residues have these angles $\phi$ and $\psi$: A, $-65$ and $-40$; B, $-120$ and $130$; C, $85$ and $5$; D, $-60$ and $120$. Say for each what it could be: in a helix, in a strand, at place 2 of a type II turn, or at place 3 of a type II turn. Which one is most likely a glycine?
:::

::: exercise exr:m1-04-through-the-membrane {level=1 kind=estimation}
The oily middle of a membrane is about \qty{3}{nm} thick. How many residues does a chain need to cross it as a helix, and how many as a strand? Which of the two shapes can cross without a partner for its NH and CO groups?
:::

::: exercise exr:m1-04-parallel-or-not {level=1 kind=data}
A program lists hydrogen bonds between strands. The first number is the residue that gives its NH, and the second is the residue whose CO takes it.

1. First pair of strands: 42 to 55, 55 to 42, 44 to 53, 53 to 44.
2. Second pair of strands: 6 to 52, 54 to 6, 8 to 54.

Which pair is parallel and which antiparallel? Say how the numbers show it.
:::

::: exercise exr:m1-04-leaning-table {level=2 kind=data}
In our ten proteins 682 of 2,174 residues are helix. Of 236 alanines 101 are helix, of 96 glutamic acids 52, of 157 valines 57, and of 187 glycines 23.

1. Calculate the ratio for each: the share of the residue in helices, divided by the share of all residues.
2. Put the four in order. Does the order agree with the costs in the table of @sec:which-residue-goes-where?
3. Valine has a ratio above 1, though it costs energy in a helix. Give a possible reason.
:::

::: exercise exr:m1-04-tilt-of-the-hair {level=2 kind=computation}
A repeat of length $d$ along a fibre gives its spot when the fibre is tilted from the upright position by an angle $\theta$ with $\sin\theta = \lambda/(2d)$. The X-rays have the wavelength $\lambda = 0.154$ nm.

1. Calculate the angle for $d = 0.15$ nm.
2. Calculate it for $d = 0.54$ nm.
3. Why did the pictures with a nearly upright hair show the turns of the coil and miss the single residues?
:::

::: exercise exr:m1-04-price-of-cis {level=2 kind=computation}
Before proline 6.5 in 100 bonds are cis, before other residues 17 in 31,005. Suppose that cis and trans stand in balance at \qty{298}{K}, where $RT = 2.48$ kJ/mol. The difference in energy is $RT \ln(\text{trans}/\text{cis})$.

1. Calculate it before proline.
2. Calculate it before other residues.
3. Name one reason why a count in folded proteins is not a fair measure of this balance.
:::

::: exercise exr:m1-04-design-a-helix {level=2 kind=context}
Design a chain of 14 residues that can form a helix with one oily and one polar side. Use only leucine (L), alanine (A), lysine (K) and glutamic acid (E). Draw the wheel, write the sequence, and say what you did at the two ends.
:::

::: exercise exr:m1-04-link-length {level=3 kind=derivation}
The alpha carbons of a helix lie on a cylinder of radius $r$. From one to the next the angle is $\theta$ and the rise is $h$.

1. Show that the distance $d$ of two neighbours obeys $d^2 = 4r^2 \sin^2(\theta/2) + h^2$.
2. For the alpha helix $\theta = 100$ degrees, $h = 0.15$ nm and $r = 0.23$ nm. Calculate $d$. Which number of this chapter do you find?
3. A strand can be seen as a helix with two residues in a turn and $h = 0.34$ nm. The distance $d$ must be the same. Calculate its radius.
:::

::: exercise exr:m1-04-count-it-yourself {level=3 kind=data}
Open the file `angles.csv` of the data set `backbone-geometry`. It lists 2,174 residues with their angles.

1. Count the residues with $\phi$ above 0 for each kind of amino acid. Which two have the largest share?
2. A person says: "A point on the right half that is no glycine is a mistake of the measurement." Judge this with your count. How were the ten proteins chosen?
:::

::: exercise exr:m1-04-proline-experiment {level=3 kind=context}
You think that a proline in the middle of the helix of GB1 spoils the protein, and that a proline at the start of the helix does not.

1. Write the prediction for each of the two changed proteins, with the reason from the hydrogen bonds.
2. Name a third protein that you need as a control for the fact that any change can do harm.
3. The protein can be warmed until it unfolds, and the temperature can be measured. Say which result would speak against your idea.
4. Name one thing that this experiment cannot tell.
:::
