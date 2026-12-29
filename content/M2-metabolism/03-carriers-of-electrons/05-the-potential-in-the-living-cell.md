---
title: The potential in the living cell
---

A battery that is nearly empty shows a lower voltage than a fresh one, though the same metals sit inside. A pair in a cell does the same. The standard potential counts for equal amounts of the empty and the full form. If a cell keeps far more of one than of the other, the pull changes.

@eq:m2-03-nernst says by how much. For a pair with two electrons, at the pH of the standard value:

$$ E' = E'^{\circ} + \frac{RT}{2F} \ln \frac{[\text{empty}]}{[\text{full}]} $$ {#eq:m2-03-in-the-cell}

In words: more of the empty form means a stronger pull on electrons. Each factor of ten in the ratio is worth about 0.03 volts, 0.0296 at 25 °C and 0.0309 at 38 °C, the temperature of a rat.

So you need one number, the ratio of $\mathrm{NAD^+}$ to NADH in the cell. It is not easy to get.

## Why grinding does not help

Grind a piece of liver in acid, and all the NAD comes out. You can measure $\mathrm{NAD^+}$ and NADH in the soup. The result has little to do with the pull that an enzyme feels, for two reasons.

*Much of it is held.* What sits in a pocket of a protein is not dissolved, and it does not count in @eq:m2-03-in-the-cell. The soup shows bound and free together.

*There are two rooms.* A [[mitochondrion>]] keeps its own NAD, and its inner membrane does not let it out. The soup mixes the two rooms.

There is a way round both problems. German biochemists proposed it in the 1950s, and Hans Krebs and his co-workers in Oxford carried it through for the liver. They did not measure NAD at all.

## Ask the partners

Lactate dehydrogenase is fast, and there is much of it in the liquid of a liver cell. Suppose it is so fast that its reaction is always close to equilibrium. Then @eq:m2-03-lactate ties four substances together:

$$ K = \frac{[\text{pyruvate}]\,[\mathrm{NADH}]}{[\text{lactate}]\,[\mathrm{NAD^+}]} = 1.11 \times 10^{-4} \quad \text{at pH 7} $$ {#eq:m2-03-lactate-k}

If you know lactate and pyruvate, the ratio of free $\mathrm{NAD^+}$ to free NADH follows. And lactate and pyruvate are easy to measure. There is much of them, and little of them sticks to proteins (@fig:m2-03-lactate-gauge).

::: figure fig:m2-03-lactate-gauge {fig=m2-03-lactate-gauge width=1 alt="Left: lactate and pyruvate, which can be measured, are joined through an enzyme to NAD and NADH, which cannot. Right: a dot plot on a logarithmic axis of the ratio of free NAD to NADH in rat liver. In the liquid of the cell 725 fed, 528 starved, 208 with diabetes; in the mitochondria 8, 5 and 10."}
A gauge made of an enzyme. (a) Lactate and pyruvate tell what cannot be seen, the free NAD and NADH. (b) The ratio of empty to full NAD in the liver of rats, in the liquid of the cell and in the mitochondria. The axis goes in factors of ten. Data from [@williamson1967].
:::

::: evidence ev:m2-03-williamson (How empty is the NAD of a liver?)
*Question.* What is the ratio of free $\mathrm{NAD^+}$ to free NADH in the liver of a living rat, and is it the same in the liquid of the cell and in the mitochondria?

*Method.* Derek Williamson, Patricia Lund and Hans Krebs froze the livers of rats as soon as possible after death by pressing them flat between blocks of metal, colder than any ice. This stops the enzymes. They measured the substances around three enzymes that use NAD: lactate dehydrogenase, which works in the liquid of the cell, and two that work in the mitochondria, for 3-hydroxybutyrate and for glutamate. They also measured equilibrium constants again under conditions close to those of a cell, at 38 °C and with salt [@williamson1967].

*Control.* In the mitochondria two different enzymes, with different partners, had to give the same ratio. If one of the reactions had been far from its equilibrium, they would most likely have disagreed. The two gave nearly the same ratio.

*Result.* In the liquid of the cell of well-fed rats there were 725 free $\mathrm{NAD^+}$ for each free NADH. In starved rats it was 528, and in rats with diabetes 208. In the mitochondria the ratio was about 8, 5 and 10.

*Rules out.* It rules out one common pool of NAD for the whole cell. It also rules out that the total in the soup tells the free ratio, because much more NADH than $\mathrm{NAD^+}$ is bound to protein.

*Open.* The method rests on the equilibrium. A later group warns that this must be tested in each kind of cell, and it is not always so [@sun2012b].
:::

::: example ex:m2-03-potential-in-liver (The pull of NAD in a fed rat)
*The liquid of the cell.* The ratio is 725, and $\ln 725 = 6.59$. At 38 °C $RT/2F$ is 0.0134 volts. So $E' = -0.32 + 0.0134 \times 6.59 = -0.23$ volts.

*The mitochondria.* The ratio is 8, and $\ln 8 = 2.08$. So $E' = -0.32 + 0.0134 \times 2.08 = -0.29$ volts.

*Compare.* The standard value is $-0.32$ volts. In the liquid of the cell NAD pulls on electrons harder than that, by 0.09 volts. (We take the standard value of 25 °C, and a pH of 7 in both rooms. Both are a simplification.)
:::

Now solve the puzzle of @sec:a-ladder-of-potentials. How can lactate, at $-0.19$ volts, give electrons to NAD, at $-0.32$? In a real liver NAD stands at about $-0.23$. Lactate and pyruvate stand at the same height, because the cell holds more lactate than pyruvate. How much more follows from @eq:m2-03-lactate-k: $1/(725 \times 1.11 \times 10^{-4}) = 12$. With twelve lactate for one pyruvate the two pairs are level, and electrons go both ways with equal ease. A little more lactate from a working muscle, and they flow to NAD. A little more pyruvate, and they flow back.

::: check chk:m2-03-starved-ratio
In a starved rat the ratio in the liquid of the cell is 528. Work out how many lactate there are for each pyruvate. Did the ratio go up or down, compared with the fed rat?
:::

## An almost empty pool that never stops

A ratio of 725 sounds like a cell that has run out of NADH. It has not. Think of a bus stop where a bus leaves every ten seconds. Few people wait there, and yet thousands travel. The amount at one moment does not tell the flow (Chapter 1, The map of metabolism).

The empty side is useful for something else. The reactions that break down food need $\mathrm{NAD^+}$ as a partner, and with 725 of it for one NADH, the balance of these reactions is shifted towards their products. In the mitochondria, where NADH hands its electrons to the respiratory chain, there is far more of the full form, and the electrons start their fall from higher up.

So the cell keeps NAD mostly empty. But some work needs a carrier that is full. For that the cell has a second pool.
