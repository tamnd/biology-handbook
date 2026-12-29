---
title: The speed of one enzyme
---

In a spinach leaf an enzyme called rubisco takes carbon dioxide out of the air. When it has all the carbon dioxide that it can use, one active site fixes about three molecules in a second at \qty{25}{°C} [@flamholz2019]. In a hot spring lives a bacterium with an enzyme called carbonic anhydrase. It joins carbon dioxide to water. One molecule of it finishes 4.4 million rounds in a second [@deluca2015].

Both numbers are for one enzyme and one second. You do not have to know how much enzyme was in the flask to compare them. But to *get* them, somebody had to know it.

## Count the rounds

::: definition def:m1-11-turnover-number (Turnover number) {lean="none: a ratio of two measured quantities"}
The **turnover number** $k_\mathrm{cat}$ is the largest number of substrate molecules that one active site turns into product in a unit of time. It is the maximum rate divided by the concentration of active sites, $k_\mathrm{cat} = V_\mathrm{max}/E_0$, and its unit is one per second.
:::

In our picture with one complex, $k_\mathrm{cat}$ is the same as $k_2$. Where an enzyme has more steps, $k_\mathrm{cat}$ is what comes out of all of them, and the slowest one weighs most. One divided by $k_\mathrm{cat}$ is the time for one round of a busy enzyme.

::: example ex:m1-11-one-round-time (One round of an invertase)
An invertase from a *Bacillus* bacterium has a turnover number of 746 per second at \qty{30}{°C}, and $K_\mathrm{M}$ = \qty{62.9}{mmol/L} for sucrose [@zhou2016].

*A busy enzyme.* One round takes $1/746 = 0.00134$ seconds, a little more than a thousandth.
:::

Michaelis and Menten could not give a turnover number. They had an extract, and nobody could say how many molecules of enzyme it held. With a modern number we can guess.

::: estimate est:m1-11-enzyme-in-the-flask (How much enzyme was in the flask?)
In the first experiment the top speed was 0.0391 degrees in a minute. With 55 degrees for one mole per litre, that is $0.0391/55 = 0.00071$ moles per litre in a minute, or $0.00071/60 = 1.2 \times 10^{-5}$ in a second.

Suppose that their yeast invertase turned over about as fast as the bacterial one above, 746 times in a second. Then the enzyme was $1.2 \times 10^{-5}/746 = 1.6 \times 10^{-8}$ moles per litre.

The thinnest sugar solution of that experiment had $5.2 \times 10^{-3}$ moles per litre. So there were more than 300,000 sugar molecules for each enzyme molecule.

The borrowed number may be wrong by a factor of ten. The conclusion stands: far more substrate than enzyme, as the law asks.
:::

## When substrate is scarce

A turnover number describes an enzyme that is full. Many enzymes in a cell are not. What counts then?

Take the law and let $[\text{S}]$ be small against $K_\mathrm{M}$. In the bottom, $K_\mathrm{M} + [\text{S}]$ is then nearly $K_\mathrm{M}$. With $V_\mathrm{max} = k_\mathrm{cat}E_0$ you get

$$ v = \frac{k_\mathrm{cat}}{K_\mathrm{M}}\,E_0\,[\text{S}] \qquad \text{for little substrate.} $$ {#eq:m1-11-scarce}

This is a rate law of the second order, as for two molecules that meet and react. The ratio in front is its rate constant.

::: definition def:m1-11-catalytic-efficiency (Catalytic efficiency) {lean="none: a ratio of two measured quantities"}
The **catalytic efficiency** of an enzyme for a substrate is $k_\mathrm{cat}/K_\mathrm{M}$. It is the rate constant for free enzyme and scarce substrate to become free enzyme and product, in litres per mole in a second.
:::

For the *Bacillus* invertase it is $746/0.0629 = 11900$ litres per mole in a second. That is below the middle of the field. From the database BRENDA, Arren Bar-Even and co-workers took several thousand constants. The middle value of $k_\mathrm{cat}$ was about 10 per second, that of $K_\mathrm{M}$ about \qty{0.1}{mmol/L}, and that of the efficiency about $10^{5}$ [@bareven2011]. The enzyme of the school book, with a million rounds in a second, is a rare one (@fig:m1-11-turnover-scale).

::: figure fig:m1-11-turnover-scale {fig=m1-11-turnover-scale width=1 alt="A scale of turnover numbers from 0.01 to 10 million per second, each step ten times the last. Restriction enzymes lie between 0.01 and 0.1, spinach rubisco at 3, the middle of 1,942 values at 10, a bacterial invertase at 746, and a carbonic anhydrase at 4.4 million. The time for one round stands beside each mark."}
Turnover numbers of a few enzymes, on a scale where each step is a factor of ten. The open ring is the median of 1,942 values. The times are for one round of a busy enzyme. They were measured at different temperatures, so read the powers of ten. Data from several papers [@bareven2011; @milo2015; @flamholz2019; @zhou2016; @deluca2015].
:::

## The limit of the water

Can the efficiency be as high as you like? No. An enzyme cannot use a substrate before it has met it, and they meet by [[diffusion>|diffusion]]. Two molecules of this size meet in water at a rate constant of about $10^{9}$ litres per mole in a second [@milo2015]. That is the ceiling. Some enzymes come close to it.

Being close to a number on paper is no proof that diffusion sets the pace. There is a better test: make the water thicker. If the enzyme waits for its substrate to arrive, it must slow down by the same factor as the diffusion.

::: evidence ev:m1-11-thick-water (Does this enzyme wait for its substrate?)
*Question.* Triosephosphate isomerase turns one small sugar phosphate into another, a step in the use of glucose. Is it limited by its own chemistry, or by the arrival of the substrate?

*Method.* Stephen Blacklow and co-workers measured $k_\mathrm{cat}/K_\mathrm{M}$ in water with more and more sucrose or glycerol. These make the solution thicker for small molecules [@blacklow1988].

*Control.* They did the same with a mutant enzyme whose $k_\mathrm{cat}$ is about a thousand times smaller. Its chemistry is slow, so it should not care how fast the substrate arrives. In a second control they used long polymers. These make a liquid thick for a spoon and leave small molecules free to move between the threads.

*Result.* For the normal enzyme, divided by the mutant, the efficiency fell in step with the thickness: twice as thick, half the efficiency. The polymers had no effect.

*Rules out.* That the chemistry on the enzyme sets the pace when substrate is scarce. A change in the chemistry could not follow the thickness one to one and ignore the polymers.

*Open.* The test cannot tell the arrival of the substrate from the departure of the product, because both go through the same water.
:::

A better active site would not make this enzyme faster at low substrate. The water is the limit.

## What the efficiency does not say

The ratio is often used to rank enzymes. Take care. Two enzymes with the same efficiency can differ a hundred times in speed, if one has a high $k_\mathrm{cat}$ and a high $K_\mathrm{M}$ and the substrate is plentiful. For one enzyme that meets *two substrates at once*, the ratio is the right number. It tells which of the two is used faster at equal concentrations. For a ranking of different enzymes it is a poor guide [@eisenthal2007].

::: check chk:m1-11-kcat
A made-up enzyme has a $V_\mathrm{max}$ of \qty{30}{µmol/L} in a second with \qty{0.05}{µmol/L} of active sites. What is its turnover number, and how long does a round take?
:::
