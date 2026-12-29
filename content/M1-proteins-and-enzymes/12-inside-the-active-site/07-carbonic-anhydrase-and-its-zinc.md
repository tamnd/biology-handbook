---
title: Carbonic anhydrase and its zinc
---

Breathe out. Much of the carbon dioxide in this breath came to your lungs as bicarbonate in the blood. Bicarbonate has to turn back into carbon dioxide before it can leave, and the blood meets the air for only about a second. In plain water this change is too slow for that.

Norman Meldrum and Francis Roughton prepared the reason from blood and described it in 1933. It is an enzyme for this one reaction, called carbonic anhydrase [@meldrum1933].

$$\mathrm{CO_2 + H_2O \rightleftharpoons HCO_3^- + H^+}$$

You know this pair from the [[bicarbonate-buffer|bicarbonate buffer]] of F2. In water at 37 °C and pH 7.1, about 11 of 100 molecules of carbon dioxide would react in the first second. Human carbonic anhydrase II turns over 1.9 million of them in a second on one active site [@wistrand1981].

## A nucleophile made from water

Carbon dioxide has a carbon that is open to attack. Water is a poor nucleophile. Hydroxide, $\mathrm{OH^-}$, is a good one, but at pH 7 there is only one ten-millionth of a mole of it in a litre. The trick is to have a hydroxide ready in the right place, without making the water around it basic.

At the bottom of a long funnel in the enzyme sits a zinc ion, $\mathrm{Zn^{2+}}$ [@liljas1972]. Three histidines hold it, numbers 94, 96 and 119, and a water molecule takes the fourth place. All four are about \qty{0.21}{nm} away and stand almost at the corners of a tetrahedron [@hakansson1992].

The zinc pulls at the electrons of this water, and that makes its hydrogens easier to lose. The water on the zinc has a pKa near 7, so in neutral surroundings about half of the enzyme molecules have a hydroxide there. This is the job of steadying a charge, done by a metal ion instead of a side chain.

Where does the carbon dioxide wait? In 2008 a team pressed the gas into crystals of the enzyme at 15 times the pressure of the air and froze them [@domsic2008]. The map showed a molecule of carbon dioxide in an oily pocket beside the zinc, its carbon \qty{0.28}{nm} from the oxygen on the zinc. It was also there when the zinc had been taken out. So the pocket holds the gas, and the zinc prepares the partner. @fig:m1-12-zinc-round shows one round.

## Around once

::: mechanism mech:m1-12-carbonic-anhydrase (Carbonic anhydrase makes bicarbonate)
1. *Attack.* The hydroxide on the zinc brings an electron pair to the carbon of carbon dioxide. One pair of a double bond moves onto an oxygen.
2. *Exchange.* Bicarbonate is now on the zinc. A new water molecule takes its place, and the bicarbonate leaves.
3. *The proton goes.* The water on the zinc loses a proton. It passes over two or more water molecules to histidine 64, at the edge of the funnel, and from there to a buffer molecule outside. The zinc has its hydroxide again.

::: figure fig:m1-12-zinc-round {fig=m1-12-zinc-round width=1 alt="Three panels, each with a zinc ion held from below by three histidines in a plum cleft. One: a hydroxide on the zinc, and beside it carbon dioxide; one red arrow goes from the hydroxide to the carbon and another from a double bond to an oxygen. Two: bicarbonate leaves the zinc on one side and a water molecule comes in on the other. Three: arrows lead a proton from the water on the zinc over two water molecules to histidine 64 and on to a buffer molecule outside."}
One round of carbonic anhydrase. The enzyme is plum, the carbon dioxide and the bicarbonate blue, the water dark. Red arrows show electron pairs. The dotted arrows show the way of the proton, and the two dark balls are water molecules. Not to scale.
:::
:::

Look back at your third answer from the start of the chapter. In step 3 a proton has to leave the active site a million times in a second. Free water cannot take it that often, because at pH 7 a proton on free water costs too much. Raja Khalifah argued that the buffer in the solution takes the proton [@khalifah1973].

::: evidence ev:m1-12-shuttle (Does histidine 64 pass the proton on?)
*Question.* The ring of histidine 64 stands \qty{0.75}{nm} from the zinc, too far to touch. Is it a relay for the proton?

*Method.* C. K. Tu and co-workers put alanine in place of histidine 64 in human carbonic anhydrase II. They measured two things apart from each other. One is the change between carbon dioxide and bicarbonate, which needs no proton to leave. The other is the release of the water made in the way back, which does need one [@tu1989].

*Control.* The unchanged enzyme, and the same two measurements with different buffers.

*Result.* Above pH 7 the first rate was the same with and without the histidine. With no buffer the second was up to 20 times slower without it. Imidazole, which is the ring of histidine as a free molecule, brought the speed back. Two other buffers did not.

*Rules out.* That histidine 64 has a part in the chemistry on carbon. Its one job is the proton, and a free molecule of the right kind can do it instead.

*Open.* The way of the proton over the water molecules is a model. A neutron study shows where the hydrogens of these waters lie at rest, at pH 10 [@fisher2010].
:::

The three histidines that hold the zinc were changed too. A negative side chain in one of the three places makes the reaction with carbon dioxide 1,000 to 100,000 times slower, because the water on the zinc loses its proton less easily [@kiefer1994]. So the protein around the metal sets how hard it pulls.

::: example ex:m1-12-zinc-numbers (How good is carbonic anhydrase?)
Measured with the human enzyme II at 37 °C and pH 7.1 [@wistrand1981]: a $k_\mathrm{cat}$ of $1.91 \times 10^{6}\ \mathrm{s^{-1}}$ and a $K_\mathrm{M}$ of 14 millimoles per litre. The reaction with no enzyme has a rate constant of $0.12\ \mathrm{s^{-1}}$.

*One round* takes $1/(1.91 \times 10^{6}) \approx 5.2 \times 10^{-7}$ seconds, about half a millionth of a second.

*The speed-up* is $1.91 \times 10^{6}/0.12 \approx 1.6 \times 10^{7}$, about 16 million times.

*The efficiency* is $k_\mathrm{cat}$ divided by $K_\mathrm{M}$: $1.91 \times 10^{6}/0.014 \approx 1.4 \times 10^{8}$ litres per mole and second. No enzyme can work faster than it meets its substrate, and Chapter 11, Measuring speed, shows that this value is close to that limit.
:::

::: check chk:m1-12-hydroxide
At pH 5 carbonic anhydrase makes bicarbonate much more slowly than at pH 8. Explain this with the water on the zinc.
:::

::: check chk:m1-12-which-job
Name the job from @fig:m1-12-four-jobs that each of these does in carbonic anhydrase: the oily pocket, the hydroxide on the zinc, the zinc, histidine 64.
:::
