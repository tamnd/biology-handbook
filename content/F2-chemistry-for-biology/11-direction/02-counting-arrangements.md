---
title: Counting arrangements
---

The missing quantity is a count. To see it, shrink the problem until you can count by hand. Take a box split into two halves, left and right, with a few gas particles free to move in it. Each particle is as likely to be in the left half as in the right. Ask a simple question: how many ways can the particles be laid out, and how many of those ways look spread out rather than gathered on one side?

Start with four particles, drawn in @fig:f2-11-two-boxes. Each particle has two choices, left or right, so the four together have $2 \times 2 \times 2 \times 2 = 16$ arrangements in all. Only one of the sixteen has all four on the left, and only one has all four on the right. The other fourteen have the particles split between the halves, two and two or three and one. The spread-out layouts are far more common for one plain reason: there are far more of them.

::: example ex:f2-11-two-boxes (The chance that all the gas is on one side)
For $N$ particles in a box split in two, each particle is on the left or the right, so there are $2^N$ arrangements in all. Exactly two of them are gathered on one side: all on the left, or all on the right. The chance of finding the gas gathered on one side is therefore
$$ \frac{2}{2^N} = 2^{1-N}. $$
For $N = 4$ this is $2^{-3} = \tfrac{1}{8}$: you would catch all four on one side about one time in eight. For $N = 100$ it is $2^{-99}$, about $1$ in $10^{30}$. For one mole, with $N$ near $6 \times 10^{23}$, the chance is so small that it never once happens in the life of the universe. The gas fills the box evenly not because a force spreads it, but because the spread-out arrangements outnumber the gathered ones beyond all counting.
:::

::: figure fig:f2-11-two-boxes {fig=f2-11-two-boxes width=0.9 alt="At the top, a single box split by a dashed line into a left half and a right half, with four small numbered dots spread two in each half. Below it, a row of five small boxes shows the possible splits: all four dots on the left; three left and one right; two and two; one left and three right; all four on the right. Under each box is the number of arrangements that give that split: one, four, six, four, one. A bracket marks the two end boxes, all on one side, as two arrangements out of sixteen. The middle, even splits, are marked as the many."}
Four particles in a split box, and the ways they can fall. Of the sixteen arrangements, only two are gathered wholly on one side, while fourteen are split between the halves. The even splits are common because there are more of them. As the number of particles grows, the gathered states become vanishingly rare, and the gas is always found spread out.
:::

The count of arrangements has a name and a measure. Ludwig Boltzmann showed in 1877 that it fixes the entropy of a state [@boltzmann1877].

::: definition def:f2-11-entropy (Entropy) {lean="none: a term of chemistry, not a statement of mathematics"}
The **entropy** of a state, written $S$, measures the number of microscopic arrangements the state allows. Boltzmann's relation gives it as
$$ S = k_\mathrm{B} \ln W, $$
where $W$ is the number of arrangements and $k_\mathrm{B}$ is the Boltzmann constant, $k_\mathrm{B} = \const{k_B}$ [@flowers2019]. A state with more arrangements has a higher entropy. Entropy is measured in joules per kelvin, J/K, and for one mole in joules per mole per kelvin, J/(mol K). A change that raises the number of arrangements has a positive entropy change, $\Delta S > 0$.
:::

The logarithm matters. It turns a count that runs into enormous numbers into an entropy that adds up gently, step by step. Join two systems and their arrangements multiply, because each arrangement of one can go with each arrangement of the other. The logarithm turns that product into a sum, so the entropies add. This is why entropy, like enthalpy, is counted per mole and summed over the parts of a reaction.

## What raises the entropy

A few plain changes raise the count of arrangements, and so raise the entropy. A gas spreading into a larger space gains arrangements, as the box showed. A solid melting to a liquid, and a liquid turning to a gas, gain arrangements, because the particles move more freely and can sit in more places. Warming a substance raises its entropy, because the extra energy can be shared among the particles in more ways. A reaction that makes more molecules of gas than it uses raises the entropy, because more free particles means more arrangements. In each case the system moves towards the state it can reach in the most ways.

::: example ex:f2-11-expansion (The entropy of letting a gas spread out)
Let one mole of gas spread into twice its first volume, so each particle now has two places to be for every one it had before. The arrangements grow by a factor of $2$ for each particle, so each particle adds $k_\mathrm{B} \ln 2$ to the entropy. Taken over one mole, the molar entropy change is
$$ \Delta S = R \ln 2 = \qty{5.76}{J/(mol K)}, $$
where the gas constant $R = N_\mathrm{A} k_\mathrm{B} = \const{R}$ [@atkins2016]. The change is positive: letting the gas spread raises its entropy. This is the dye of the opening, counted. The dye spreads because the spread-out state has the higher entropy, and nothing drives it but the count of arrangements.
:::

So entropy is the second quantity, the one Berthelot's rule left out. It is not a heat and not a force. It is a count of how many ways a state can be built. A change tends to run towards higher entropy because the high-entropy state is the one the system can fall into in the most ways. The next section raises this tendency to a law.

::: check chk:f2-11-count
A box split in two holds three particles, each as likely to be left as right. How many arrangements are there in all, and how many have all three on one side? What is the chance of finding all three on one side?
:::

::: check chk:f2-11-which-way
For each change, say whether the entropy rises or falls: (a) ice melts to water; (b) water vapour settles to dew; (c) a drop of ink spreads through water.
:::

::: check chk:f2-11-log
Entropy is $S = k_\mathrm{B} \ln W$. Two systems are joined, and the number of arrangements of the pair is the product of the two counts. Explain why the entropy of the pair is the sum of the two entropies.
:::
