---
title: The law of the steady state
---

Pull the plug out of a sink and open the tap. The water rises for some seconds and then stands still. It is not the same water: it runs in and out all the time. But the higher the water stands, the faster it leaves, and at some height as much leaves as comes in. From then on the level stays.

The complex of enzyme and substrate behaves like the water in the sink. From this one idea you get the whole law.

## Four things that happen

@fig:m1-11-one-round follows one enzyme.

::: mechanism mech:m1-11-one-round (The rounds of an enzyme)
1. A free enzyme and a substrate drift in the water and knock into each other. If the substrate meets the active site the right way round, a complex forms. This happens more often when there is more of either.
2. The complex holds together by weak contacts. For a moment nothing else happens.
3. In some complexes the contacts give way before anything has reacted. The substrate leaves as it came.
4. In the others the substrate reacts. The products leave, and the enzyme is free for the next round.

::: figure fig:m1-11-one-round {fig=m1-11-one-round width=1 alt="Four panels with a plum enzyme that has a notch. In a a blue substrate of two rings comes towards the notch, with k index 1. In b it sits in the notch. In c the whole substrate leaves again, with k index minus 1. In d the two rings leave apart, with k index 2."}
One round. The enzyme is plum and the substrate blue. The complex in (b) has two ways out: back (c), or on to the products (d). The letters are the rate constants of the three steps. A drawing, not to scale.
:::
:::

Each step has a [[rate-constant|rate constant]]. Step 1 has $k_1$, and its rate is $k_1$ times the free enzyme times the substrate. Step 3 has $k_{-1}$ and step 4 has $k_2$. Both start from the complex, so both rates are a constant times the complex. A step back from the products to the complex is left out. In the first minutes there are hardly any products.

## The level stands still

Mix enzyme and substrate at time zero. No complex is there, so it can only form. Soon there is more of it, so more falls apart. After a short time as many complexes fall apart in a second as are made. That is the *steady state*. George Briggs and J. B. S. Haldane put it into the theory of enzymes in 1925 [@briggs1925]. Michaelis and Menten had assumed something narrower: that the substrate comes and goes so often that the reaction hardly disturbs the balance.

@fig:m1-11-flat-complex shows it for made-up numbers. The complex climbs to its level in a few hundredths of a second. Then it stays nearly flat for seconds, while the substrate falls and the product rises.

::: figure fig:m1-11-flat-complex {fig=m1-11-flat-complex width=1 alt="Two plots calculated with made-up numbers. Left, the first tenth of a second: the complex rises and is flat at 0.83 micromoles per litre after about 0.04 seconds. Right, the first 20 seconds: the substrate falls from 100 to 26 and the product rises from 0 to 73 micromoles per litre, while the complex, drawn a hundred times enlarged, falls slowly."}
The steady state, calculated from the three rates with made-up numbers. The flask holds \qty{1}{µmol/L} of enzyme and \qty{100}{µmol/L} of substrate. $k_1$ is 1 per µmol/L in a second, $k_{-1}$ is 15 and $k_2$ is 5 per second. Left: the first tenth of a second. Right: the next twenty seconds. The complex is drawn a hundred times too large there.
:::

The level is not fixed for ever. When the substrate runs low, it sinks slowly. "Steady" means that it changes far more slowly than complexes come and go. For that, there must be much more substrate than enzyme, so that filling the enzyme uses up hardly any substrate.

## From the level to the law

::: derivation der:m1-11-rate-law (The rate law from the steady state) {lean="none: algebra with the rate constants of a chemical picture; its half point is a proposition of its own"}
Write $E_0$ for all of the enzyme, free and busy, and square brackets for concentrations.

*Made equals lost.* In a second $k_1[\text{E}][\text{S}]$ complexes are made, and $(k_{-1} + k_2)[\text{ES}]$ are lost. In the steady state the two are equal. Bring the rate constants to one side:

$$ \frac{[\text{E}][\text{S}]}{[\text{ES}]} = \frac{k_{-1} + k_2}{k_1} = K_\mathrm{M}. $$ {#eq:m1-11-km}

The three constants come together in one, and we give it a name of its own, $K_\mathrm{M}$. It is a concentration.

*Free is all minus busy.* Put $[\text{E}] = E_0 - [\text{ES}]$ into the equation and multiply by $[\text{ES}]$. That gives $(E_0 - [\text{ES}])[\text{S}] = K_\mathrm{M}[\text{ES}]$, and so

$$ [\text{ES}] = E_0\,\frac{[\text{S}]}{K_\mathrm{M} + [\text{S}]}. $$

*The rate.* Product appears at the rate $v = k_2[\text{ES}]$. The largest rate comes when all of the enzyme is busy, $V_\mathrm{max} = k_2 E_0$. So

$$ v = \frac{V_\mathrm{max}\,[\text{S}]}{K_\mathrm{M} + [\text{S}]}. $$ {#eq:m1-11-rate-law}
:::

::: law law:m1-11-michaelis-menten (The Michaelis-Menten equation) {evidence=lab:m1-11-table-of-1913 lean="none: an empirical law of biochemistry; its half point is a proposition of its own"}
The **Michaelis-Menten equation** says that the first rate of an enzyme reaction is the maximum rate times the share $[\text{S}]/(K_\mathrm{M} + [\text{S}])$, where $[\text{S}]$ is the concentration of the substrate. It holds for an enzyme with one kind of active site, at a fixed temperature and pH, with far more substrate than enzyme and no products yet.
:::

In words: the rate is the top rate times the share of the enzyme that is busy. If this looks like the binding curve of Chapter 8, Holding on, that is no accident. Both count full pockets.

::: example ex:m1-11-one-point (Test the law on one flask)
For the second experiment of 1913 the best values are $V_\mathrm{max}$ = 0.0801 degrees in a minute and $K_\mathrm{M}$ = \qty{17.8}{mmol/L}. Section 6 shows how to find them. What should the flask with \qty{48}{mmol/L} give?

*Step 1. The share that is busy.* $48/(17.8 + 48) = 0.729$.

*Step 2. Times the top rate.* $0.0801 \times 0.729 = 0.0584$ degrees in a minute.

*Step 3. Compare.* The paper has 0.0583. One point is no test yet. Seven points on one curve with two constants are a better one.
:::

## Has anybody seen the complex?

For thirty years ES was a letter on paper. The rates fitted the law, but other ideas could give a curve that levels off too. Then somebody watched the complex come and go.

::: evidence ev:m1-11-coloured-complex (Is there a complex, and does it behave as the law says?)
*Question.* Does an enzyme form a complex with its substrate, and do its rate constants add up to the measured $K_\mathrm{M}$?

*Method.* Peroxidase is a brown plant enzyme with an iron atom. It takes hydrogen peroxide as its substrate and changes colour when the two combine. In 1943 Britton Chance followed this colour in the first moments after mixing, at about \qty{25}{°C}. From the rise and the fall of the colour came the rate constants of the steps [@chance1943].

*Control.* $K_\mathrm{M}$ was found in three ways that do not lean on each other. One is the course of the complex in time, one its level in the steady state, and one the appearance of the final product.

*Result.* The complex forms with a rate constant of $1.2 \times 10^{7}$ litres per mole in a second, give or take a third. It breaks down 4 to 5 times in a second. The three values of $K_\mathrm{M}$ were 0.44, 0.41 and \qty{0.50}{µmol/L}.

*Rules out.* That the complex is only a way of speaking. It is a substance with a colour, and it comes and goes as fast as the theory asks.

*Open.* This is one enzyme. Many enzymes pass through several complexes in one round, and then $k_2$ stands for more than one step.
:::

::: simulation sim:m1-11-mm (An enzyme at work, second by second) {sim=mm}
The program `mm` follows the free enzyme, the substrate, the complex and the product in time, and it does not use the law of Michaelis and Menten. The numbers are made up: 1 µM of enzyme, 100 µM of substrate, $K_\mathrm{M} = 20$ µM and $V_\mathrm{max} = 5$ µM/s. It writes the course to `sims/M1/mm/out/`. The complex reaches its peak after 0.08 seconds. The rate is then 4.16 µM/s, and the law gives 4.17. Half of the product is there after 12.8 seconds. With as much enzyme as substrate, 20 µM of each, the rate is 35 percent of $V_\mathrm{max}$, and the law says 50 percent. So the law needs far less enzyme than substrate, or far less than $K_\mathrm{M}$.

*What it leaves out.* The product cannot go back, and it does not block the enzyme. The enzyme never tires, and the temperature and the pH stay the same. The amounts are so large that chance does not count.

*What to change.* In the folder `sims`, run `go run ./M1/mm -substrate 20`. The substrate now equals $K_\mathrm{M}$, and the rate is 2.45 µM/s, almost half of $V_\mathrm{max}$. Then run it with `-enzyme 2`. Say first which of the two will change, $K_\mathrm{M}$ or $V_\mathrm{max}$.
:::

::: check chk:m1-11-sink
In the sink, what plays the part of the substrate that arrives, of the complex, and of the two ways out? What happens to the level when you open the tap further?
:::

::: check chk:m1-11-two-shares
An enzyme has a $K_\mathrm{M}$ of \qty{2}{mmol/L}. What share of it is busy at \qty{1}{mmol/L} of substrate, and at \qty{6}{mmol/L}?
:::
