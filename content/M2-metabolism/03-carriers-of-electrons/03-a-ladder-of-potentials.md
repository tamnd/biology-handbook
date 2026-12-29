---
title: A ladder of potentials
---

In F2 you dropped zinc into blue copper sulfate, and the metal dissolved. Zinc held its electrons less firmly than copper, and the [[electrochemical-series|electrochemical series]] put both on one scale in volts. The higher the potential, the stronger the pull on electrons. Oxygen stood near the top at $+1.23$ volts, and hydrogen ions at 0.

The same scale works for food. Lactate and pyruvate are a pair, as zinc and its ion are. So are NADH and $\mathrm{NAD^+}$. But there is a snag. The table of F2 is made for water with one mole of $\mathrm{H^+}$ in a litre, which is pH 0. A cell would not live in that. Its water has a pH near 7, with ten million times fewer protons.

## Move the zero to pH 7

Protons take part in many half-reactions. Then fewer protons change the pull. How much? The relation of F2 between free energy and concentration gives the answer.

::: derivation der:m2-03-ph-shift (What pH does to a potential) {lean="none: algebra with a measured relation of chemistry between free energy and concentration"}
Take a half-reaction that uses $n$ electrons and $h$ protons, with every other substance at its standard state.

*From F2.* $\Delta G = \Delta G^\circ + RT \ln Q$, and $\Delta G = -nFE$. Divide by $-nF$:

$$ E = E^\circ - \frac{RT}{nF} \ln Q $$ {#eq:m2-03-nernst}

*The protons.* They stand on the side of what is used, so $Q = 1/[\mathrm{H^+}]^h$, and $\ln Q = h \times \mathrm{pH} \times \ln 10$.

*At 25 °C.* The factor $RT \ln 10/F$ is 0.0592 volts. So

$$ E = E^\circ - \qty{0.0592}{V} \times \frac{h}{n} \times \mathrm{pH} $$ {#eq:m2-03-ph-shift}
:::

In words: for each step of pH, a pair that takes one proton with each electron loses 59 thousandths of a volt.

::: example ex:m2-03-two-ends (The two ends of the ladder at pH 7)
*Hydrogen.* $\mathrm{2H^+ + 2e^- \rightarrow H_2}$ has $h/n = 1$. The shift is $0.0592 \times 7 = 0.414$ volts. So the potential goes from 0 to $-0.41$ volts. The table that we use below prints $-0.42$.

*Oxygen.* $\mathrm{O_2 + 4H^+ + 4e^- \rightarrow 2H_2O}$ also has $h/n = 1$. It goes from $1.23$ down by the same 0.41, to $+0.82$ volts.

*Copper.* $\mathrm{Cu^{2+} + 2e^- \rightarrow Cu}$ has no proton. It stays at $+0.34$ volts.
:::

Both ends of the ladder came down together, so the distance between them is still 1.23 volts. A pair with one proton for two electrons, as NAD, comes down by half as much.

::: definition def:m2-03-standard-potential (Biochemical standard potential) {lean="none: a term of chemistry, not a statement of mathematics"}
The **biochemical standard potential** $E'^{\circ}$ of a pair is its electrode potential at pH 7, when each other dissolved substance is at one mole per litre and each gas at a pressure of one bar. Unless we say something else, the temperature is 25 °C.
:::

The small prime stands for pH 7. Watch for it.

::: check chk:m2-03-shift-half
A pair takes two electrons and one proton. Its potential at pH 7 is $-0.32$ volts. What is it at pH 8? And at pH 6?
:::

## The ladder

@fig:m2-03-ladder is the figure to remember from this chapter. The distances are to scale.

::: figure fig:m2-03-ladder {fig=m2-03-ladder width=1 alt="A vertical scale of potentials at pH 7, to scale. From the top: hydrogen at minus 0.42 volts, NAD and NADP at minus 0.32, pyruvate and lactate at minus 0.19, fumarate and succinate at plus 0.03, ubiquinone at plus 0.06, cytochrome c at plus 0.25, oxygen and water at plus 0.82. A long bar stands for FAD in enzymes. An arrow shows that electrons fall downwards."}
The ladder of potentials at pH 7 and 25 °C, each other substance at its standard state, drawn to scale. We put the lowest potential at the top, so electrons fall downwards. FAD has a bar and not a line, because its potential depends on the enzyme that holds it. Values from a textbook [@jakubowski].
:::

F2 drew the strong takers at the top. Here they are at the bottom, so that "down" for electrons is down on the page. Both ways are in use, and the numbers are the same.

| Pair, empty and full | Electrons | $E'^{\circ}$ in volts |
| --- | --- | --- |
| $\mathrm{H^+}$ and $\mathrm{H_2}$ | 2 | $-0.42$ |
| $\mathrm{NAD^+}$ and NADH | 2 | $-0.32$ |
| $\mathrm{NADP^+}$ and NADPH | 2 | $-0.32$ |
| pyruvate and lactate | 2 | $-0.19$ |
| fumarate and succinate | 2 | $+0.03$ |
| ubiquinone and its full form | 2 | $+0.06$ |
| cytochrome c with $\mathrm{Fe^{3+}}$ and with $\mathrm{Fe^{2+}}$ | 1 | $+0.25$ |
| oxygen and water | 4 | $+0.82$ |

The [[ubiquinone>]] and the [[cytochrome>]] in the table are carriers further on, and Chapter 7 tells what they are. These are the values of one textbook [@jakubowski]. Another book may differ in the second decimal, and for ubiquinone, which sits in a membrane, by more. The rule for reading is the one of F2 (@prin:f2-16-electron-flow): electrons flow from the lower potential to the higher. So NADH can hand electrons to any pair below it in @fig:m2-03-ladder.

Now you see where the rule of thumb of the last section comes from. Succinate stands at $+0.03$, far below NAD. Its electrons would have to climb 0.35 volts to get to $\mathrm{NAD^+}$. A flavin near zero can take them.

But wait. Lactate stands at $-0.19$ and NAD at $-0.32$, above it. Lactate gives its electrons to $\mathrm{NAD^+}$ all the same, in your liver, at this moment. That is uphill on the ladder. Keep the puzzle. @sec:the-potential-in-the-living-cell solves it.

## How do we know the numbers?

Dip a copper wire into copper sulfate and a voltmeter shows a potential. Lactate and pyruvate do not exchange electrons with a wire. The way round is an enzyme and an equilibrium.

::: example ex:m2-03-two-roads (Two roads to the same distance)
Mix lactate, $\mathrm{NAD^+}$ and the enzyme lactate dehydrogenase, and wait until nothing changes any more. You can measure NADH by its light at 340 nanometres. For @eq:m2-03-lactate at pH 7 the [[equilibrium-constant|equilibrium constant]] is $1.11 \times 10^{-4}$, at 38 °C [@sun2012b; @williamson1967].

*From the constant.* At equilibrium the two pairs have the same potential, so $\Delta E'^{\circ} = (RT/2F) \ln K$. At 38 °C the factor $RT/2F$ is 0.0134 volts. $\ln(1.11 \times 10^{-4}) = -9.1$, and $0.0134 \times (-9.1) = -0.12$ volts.

*From the ladder.* $-0.32 - (-0.19) = -0.13$ volts.

The two agree within a hundredth of a volt.
:::

So one pair can be fixed against another by letting an enzyme bring them to rest. A chain of such measurements ends at a pair that does speak to a wire.

::: check chk:m2-03-read-the-ladder
Use @fig:m2-03-ladder. All substances are at their standard state, at pH 7.

1. Can NADH reduce fumarate?
2. Can reduced cytochrome c reduce ubiquinone?
3. A dye has an $E'^{\circ}$ of $+0.01$ volts. Which pairs on the ladder could turn it colourless?
:::
