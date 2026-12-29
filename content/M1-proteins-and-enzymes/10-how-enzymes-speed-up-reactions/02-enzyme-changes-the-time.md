---
title: What an enzyme changes is the time
---

A bowl of sugar stands in a kitchen. The sugar could burn with the oxygen of the air to carbon dioxide and water, and that reaction runs downhill by a large amount of free energy. Yet the sugar in the bowl is still sugar. *Downhill* says where a reaction can go. It does not say when (Volume F2, Chapter 11).

How long would the reactions of your cells take with no enzyme? For a long time nobody knew. Richard Wolfenden and co-workers have measured it for one reaction after another.

## From half a minute to a million million years

@fig:m1-10-half-lives shows six reactions that go on in your cells. For each one it gives the [[half-life]] in plain water at \qty{25}{°C} with no enzyme: the time after which half of the molecules have reacted [@stockbridge2010]. Each big step to the right is a thousand times longer.

::: figure fig:m1-10-half-lives {fig=m1-10-half-lives width=1 alt="A chart with a time axis from a thousandth of a second to more than a million million years. Six dots give half-lives with no enzyme: bicarbonate 27 seconds, ATP and glucose 6 years, a peptide bond 600 years, fumarate 700,000 years, OMP 78 million years, a phosphate ester 1.1 million million years. A plum dot for OMP with its enzyme stands at 18 thousandths of a second. A dashed line marks the age of the Earth."}
Six reactions of the cell in water at \qty{25}{°C}, with no enzyme. Each dot is a half-life. The plum dot shows what one enzyme makes of the fifth reaction. Data from Stockbridge and others and from Miller and Wolfenden [@stockbridge2010; @miller2002]. For ATP and glucose, the glucose is at \qty{1}{mol/L}.
:::

The fastest needs half a minute: bicarbonate gives off carbon dioxide. Even that is too slow for your lungs, because blood passes a lung bubble in about a second. The slowest is the cut of a phosphate from its sugar or its protein by water. Its half-life is 1.1 million million years, more than two hundred times the age of the Earth.

How can anybody measure 78 million years? You do not wait for it. You heat the solution. Anna Radzicka and Richard Wolfenden sealed orotic acid in quartz tubes, heated them far above the boiling point of water, and measured how fast it lost its carbon dioxide at several temperatures [@radzicka1995]. Plot the logarithm of the rate constant against one divided by the temperature, and the points for the hot tubes lie on a straight line. The [[activation-energy|activation energy]] sets its slope. Follow the line down to room temperature and read off the rate. That last step is a stretch, and an error in the slope grows on the way. So read 78 million as "some tens of millions", and not as 77 or 79.

## The size of the help

Now the same reaction with its enzyme. The molecule is called orotidine 5'-phosphate, OMP for short. Your cells make it on the way to two of the letters of RNA. It must lose a carbon dioxide to become the next stage. In water it waits for 78 million years. In the active site of OMP decarboxylase half of the molecules are done after 18 milliseconds [@miller2002].

::: definition def:m1-10-rate-enhancement (Rate enhancement) {lean="none: a ratio of two measured numbers"}
The **rate enhancement** of an enzyme is the [[rate-constant|rate constant]] of the reaction in the active site, divided by the rate constant of the same reaction in water with no enzyme. Both are taken at the same temperature and pH.
:::

A rate constant of first order is $\ln 2$ divided by the half-life. In the ratio the $\ln 2$ drops out. So you can divide the two half-lives, the long one by the short one.

::: example ex:m1-10-omp (From 78 million years to 18 milliseconds)
*Step 1. Bring both to seconds.* A year has $3.156 \times 10^{7}$ seconds. So the slow half-life is $78 \times 10^{6} \times 3.156 \times 10^{7} = 2.46 \times 10^{15}$ seconds. The fast one is 0.018 seconds.

*Step 2. Divide.* $2.46 \times 10^{15}/0.018 = 1.4 \times 10^{17}$.

*Step 3. Read it.* The enzyme makes the reaction about $10^{17}$ times faster.

*Step 4. Doubt it.* The first number comes from a long stretch of a line. If it is wrong by a factor of three, the answer lies between $5 \times 10^{16}$ and $4 \times 10^{17}$. The power of ten hardly moves, and it is the power of ten that we want.
:::

This is one of the largest rate enhancements known. Most enzymes stay far below it. Hexokinase of yeast, which you will meet in Section 4, and two other enzymes that use ATP reach between $10^{12}$ and $10^{14}$ [@stockbridge2009].

## From a factor to a barrier

Even so, the barrier has not gone. Remember from Volume F2 how steeply the rate depends on the barrier: the rate constant contains the factor $e^{-E_\mathrm{a}/(RT)}$. Turn this round, and you get the height by which the barrier fell:

$$ \text{drop of the barrier} = RT \ln(\text{rate enhancement}). $$

Put in one factor of ten at \qty{25}{°C}, with $R = \const{R}$. At \qty{298}{K} the product $RT$ is 2478 joules for each mole, and $\ln 10 = 2.303$. So one factor of ten in the rate costs $2478 \times 2.303 = 5707$ joules, a drop of the barrier of about \qty{5.7}{kJ/mol}. Keep this number.

To pull two water molecules apart you break one [[hydrogen-bond|hydrogen bond]], and that takes about \qty{20}{kJ/mol}. A quarter of it is enough for a factor of ten. Weak contacts can do this work.

::: example ex:m1-10-seventeen-steps (How far did the barrier fall?)
OMP decarboxylase has 17 factors of ten. So its barrier is lower by $17 \times 5.7 = 97$ kilojoules for each mole.

A bond between two carbon atoms holds about 350 kilojoules for each mole. So the enzyme lowers the barrier by less than a third of one bond, and saves 78 million years.

Turn it round. An enzyme that loses one contact worth \qty{5.7}{kJ/mol} at the top of the barrier is ten times slower. Small energies are large in time.
:::

## Compare like with like

There is a trap here. Many books write that urea in water has a half-life of about 40 years at \qty{25}{°C}, and divide by the millisecond of urease. The 40 years are right. But when urea falls apart by itself, it does not react with water. It throws off an ammonia and leaves another molecule behind [@callahan2005]. The enzyme makes urea react with water, and that is a different reaction.

With no enzyme it is so slow that the other one hides it. The rate enhancement of urease is therefore larger than the 40 years suggest, and its true value is not known. So ask of each such number: faster than *what*, and was it the same reaction?

## Slow is useful

The long half-lives are no fault that enzymes repair. The chains of your proteins could be cut by the water in which they swim, and that reaction runs downhill. With a half-life of 600 years for each bond, a protein can work for days or weeks before water harms it. ATP and glucose can float side by side for years.

So the cell is full of reactions that *could* run and do not. An enzyme lets one of them go, at one place. If every reaction were fast without help, there would be nothing to switch.

::: check chk:m1-10-half-life-ratio
A made-up reaction has a half-life of 30 years in water and of 0.1 seconds in an active site. How large is the rate enhancement, to one power of ten?
:::

::: check chk:m1-10-barrier-from-factor
An enzyme makes its reaction a million times faster at \qty{25}{°C}. By how much did the barrier fall?
:::

::: check chk:m1-10-hot-tubes
Why did the chemists have to heat their tubes, and what did they have to believe when they gave a value for \qty{25}{°C}?
:::
