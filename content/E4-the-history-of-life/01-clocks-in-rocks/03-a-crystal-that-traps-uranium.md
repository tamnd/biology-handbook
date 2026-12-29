---
title: A crystal that traps uranium
---

Some kilometres under a volcano a body of melted rock cools. Crystals begin to grow in it, first small ones, then larger ones, as sugar crystals grow in a jar of syrup on a window sill. Among them is a hard, heavy mineral that is in most granites and in many sands: zircon. It is made of zirconium, silicon and oxygen, and its crystals are small columns with a square cross-section and a pointed roof at each end.

Zirconium atoms stand in the crystal in regular rows. An atom of uranium is similar enough to take such a place now and then, so a growing zircon always takes in a little uranium. In the zircons of this chapter it is about 60 to 140 grams in each million grams [@valley2015; @wiedenbeck1995]. An atom of lead does not fit: it has the wrong size and the wrong charge, and the growing crystal leaves it out [@condon2024]. So a new crystal of zircon has uranium in it and almost no lead.

Then the uranium begins to turn into lead.

## One atom, and a million million

A uranium atom is not stable. At some moment its nucleus throws out a small piece, and what is left is an atom of another element, not stable either. For uranium-238, the common [[isotope>]] of uranium, a chain of 14 such steps ends at lead-206, and lead-206 lasts. The steps in the middle are short beside the first one, so for our clock we may say: one atom of uranium-238 goes, and one atom of lead-206 comes.

When does a given atom go? Nobody can say. A uranium atom does not grow old. One that has waited for four billion years is no different from one that has waited for a day. In each year it has the same chance to decay as in the year before. Heat and pressure make no difference that matters for the clock.

::: definition def:e4-01-decay-constant (Decay constant) {lean="none: a definition of physics; the formula built on it is in the next section"}
The **decay constant** $\lambda$ of a kind of atom is the chance that one such atom decays in one unit of time, for a time that is short beside its half-life. Its unit is one over a time, for example 1/year.
:::

For uranium-238 the decay constant is $1.55125 \times 10^{-10}$ for each year [@jaffey1971; @schon2004]. So in one year about 1 atom in 6.4 billion decays, where a billion is a thousand million. For one atom that is a lottery. But a crystal the size of the grain in the opening picture holds about twenty million million uranium atoms, and in a crowd of that size the lottery becomes a law. Ten tosses of a coin can give eight heads, but ten million give a share close to one half.

## Halves of halves

Take 64 atoms and let them wait. After a certain time half of them have decayed. Which ones is chance, but the time for the half is fixed for each kind of atom, and it is called the [[half-life>]]. Now 32 are left. In the next half-life half of them go, and 16 are left. Then 8. @fig:e4-01-decay-strip shows it, and you can fill in the table by hand.

::: figure fig:e4-01-decay-strip {fig=e4-01-decay-strip width=1 alt="Four square crystals in a row, each with 64 small circles in 8 rows, after 0, 1, 2 and 3 half-lives. In the first all 64 circles are filled, for uranium. In the second 32 are filled and 32 hollow, for lead. In the third 16 are filled and 48 hollow. In the fourth 8 are filled and 56 hollow. The hollow circles lie at random places."}
One crystal at four times. Filled: uranium. Hollow: lead. A computer chose the atoms that decay by chance, and the numbers were set to the expected ones. In a real crystal they would stray by a few.
:::

| Half-lives | Uranium left | Lead made | Lead for each uranium |
| --- | --- | --- | --- |
| 0 | 64 | 0 | 0 |
| 1 | 32 | 32 | 1 |
| 2 | 16 | 48 | 3 |
| 3 | 8 | 56 | 7 |

Look at the last column, for this is the hand of the clock. You never see the number of uranium atoms at the start. But the ratio of lead to uranium is in the crystal today, and each value of it belongs to one age. For uranium-238 the half-life is 4,468 million years, close to the age of the Earth. So since the Earth formed, about half of its uranium-238 has gone.

::: simulation sim:e4-01-decay-clock (A clock that ticks by chance) {sim=decay-clock}
The program `decay-clock` starts with a crystal of 1,000 parent atoms and no daughter atoms. Chance decides when each atom decays, one after the other. The half-life is 4,468 million years, that of uranium-238 [@jaffey1971]. The other numbers are made up. The program reads the age from the atoms with $t = \ln(1 + D/P)/\lambda$ and writes it to `sims/E4/decay-clock/out/`. After one half-life 509 parent atoms and 491 daughter atoms are there, and they give 4,353 million years. The two numbers were equal a little later, after 4,568 million years. Equal numbers always give one half-life, 4,468. So a small crystal is a clock with errors. The program then makes 2,000 crystals that are all 3,000 million years old. Their mean age is 2,997 million years, with a standard deviation of 158. Theory gives 157. A crystal of 10,000 atoms has a spread of only 49 million years.

*What it leaves out.* Uranium becomes lead through a chain of other atoms, and the program takes the chain as one step. The crystal holds no lead at the start. A real crystal has far more atoms than 1,000, so the range of a real date comes from the measurement and not from this kind of chance.

*What to change.* In the folder `sims`, run `go run ./E4/decay-clock -atoms 100`. The spread of the ages grows to 501 million years. Then run it with `-lost 0.1`, so that each crystal loses a tenth of its daughter atoms before you measure it. Before you look, say if the ages come out too high or too low, and if a larger crystal would help.
:::

## A half-life that nobody has waited for

How can anybody know such a half-life? By counting. You weigh a piece of pure uranium-238, so you know how many atoms it holds. Each decay throws out a particle that a counter can catch. Divide the counts of a year by the number of atoms, and you have the decay constant.

::: example ex:e4-01-count-the-clicks (The decay constant from one milligram)
One milligram of uranium-238 holds $2.53 \times 10^{18}$ atoms. Only the first step of the chain is counted, and a perfect counter would catch 12.4 of these decays in each second. A year has $3.156 \times 10^{7}$ seconds.

*Decays in one year.* $12.4 \times 3.156 \times 10^{7} = 3.91 \times 10^{8}$.

*Share of the atoms.*
$$ \frac{3.91 \times 10^{8}}{2.53 \times 10^{18}} = 1.55 \times 10^{-10} \text{ for each year.} $$

This agrees with the value above. Nobody has to wait for the half of the atoms.
:::

The measurement on which most dates still rest was made in this way and published in 1971. It gives 4,468.3 million years for uranium-238, with a range of 2.4 million years, and 703.8 million years for its rarer sister uranium-235, with a range of 0.5 million [@jaffey1971]. A review in 2004 found that this one careful study carries nearly all the weight, and it asked for a new one [@schon2004].

Could the constant itself have been different long ago? The question is fair, and it has a test. Two kinds of uranium decay by different chains. If their rates had changed, they would hardly have changed in step, and their ages would not agree (@sec:two-clocks-in-one-crystal).

::: check chk:e4-01-fifteen-to-one
A crystal has 15 lead-206 atoms for each uranium-238 atom, and it began with no lead. How many half-lives have passed? How many years would that be, and what do you conclude about a crystal from the Earth?
:::
