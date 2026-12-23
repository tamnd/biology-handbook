---
title: Ka and pKa
---

The last section split acids into two heaps, strong and weak. That is too coarse. Among weak acids, some split more than others, and the differences decide how blood holds its pH and how a drug moves through the body. To rank weak acids we need a number, not a heap. That number is the equilibrium constant of the splitting reaction, and it has a name of its own.

## The acid dissociation constant measures how far an acid splits

A weak acid in water sits at equilibrium, so it has an [[equilibrium-constant]]. For the general acid $\mathrm{HA}$,
$$ \mathrm{HA} + \mathrm{H_2O} \rightleftharpoons \mathrm{H_3O^+} + \mathrm{A^-}, $$
the constant is written with water left out, as the pure solvent, following the rule of Chapter 13:
$$ K_\mathrm{a} = \frac{[\mathrm{H^+}]\,[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
This is the acid dissociation constant. A large $K_\mathrm{a}$ means the top of the fraction is large: many ions, little whole acid, so the acid splits far. A small $K_\mathrm{a}$ means the reverse. Acetic acid has $K_\mathrm{a} = 1.8 \times 10^{-5}$, a small number that matches its weak splitting [@flowers2019].

::: definition def:f2-14-ka (Acid dissociation constant) {lean="none: a term of chemistry, not a statement of mathematics"}
The **acid dissociation constant** $K_\mathrm{a}$ of an acid $\mathrm{HA}$ is the equilibrium constant of its splitting in water, $K_\mathrm{a} = [\mathrm{H^+}][\mathrm{A^-}] / [\mathrm{HA}]$. A larger $K_\mathrm{a}$ means the acid splits further and is the stronger acid. The matching constant for a base is the base dissociation constant $K_\mathrm{b}$.
:::

## pKa puts the constant on a readable scale

The values of $K_\mathrm{a}$ are tiny and span many powers of ten, the same trouble that pH solved for the hydrogen ion. The same fix works. Take the negative logarithm:
$$ \mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}. $$
Acetic acid, with $K_\mathrm{a} = 1.8 \times 10^{-5}$, has $\mathrm{p}K_\mathrm{a} = 4.7$. Now the minus sign flips the sense, so read it with care. A small $\mathrm{p}K_\mathrm{a}$ means a large $K_\mathrm{a}$ and a stronger acid. A large $\mathrm{p}K_\mathrm{a}$ means a weaker acid. A strong acid has a $\mathrm{p}K_\mathrm{a}$ below zero.

::: definition def:f2-14-pka (pKa) {lean="none: a term of chemistry, not a statement of mathematics"}
The **pKa** of an acid is the negative base-ten logarithm of its acid dissociation constant, $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$. A lower pKa marks a stronger acid that splits further. The pKa of an acid equals the pH at which the acid is half split, so it is the natural label for where an acid changes over.
:::

## The half point reads the pKa straight off a titration

Add a strong base to a weak acid a little at a time, and record the pH after each addition. The plot of pH against base added is a titration curve, drawn in @fig:f2-14-titration. It climbs slowly, then steeply through the point where the base exactly matches the acid, then slowly again. The useful feature is the half point, where half the acid has been turned into its conjugate base. There $[\mathrm{HA}] = [\mathrm{A^-}]$, so in the expression for $K_\mathrm{a}$ the two cancel and $K_\mathrm{a} = [\mathrm{H^+}]$, which means
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} \quad \text{at the half point.} $$
So you can read the pKa of a weak acid straight off the graph. This half point is also the flattest, most stable part of the curve, and @sec:acids-and-bases-of-life shows why living systems work there.

::: figure fig:f2-14-titration {fig=f2-14-titration width=0.9 alt="A titration curve with volume of strong base added on the horizontal axis and pH on the vertical axis, running from about pH 3 up to about pH 11. The curve rises gently, then steeply through a point marked the equivalence point near pH 8 to 9, then gently again. A point halfway to the equivalence point is marked the half point, with a horizontal dashed line from it to the pH axis showing pH equals pKa. A short note reads at the half point half the acid is split, so pH equals pKa."}
A weak acid titrated with a strong base. The curve is gentle at the ends and steep through the equivalence point, where the base exactly matches the acid. At the half point, halfway to equivalence, exactly half the acid is split, so the pH equals the pKa and can be read straight off the axis.
:::

::: example ex:f2-14-ka-to-pka (From Ka to pKa and back)
An acid has $K_\mathrm{a} = 1.0 \times 10^{-4}$. Find its pKa. A second acid has a pKa of 9.2. Which is the stronger acid?

For the first, $K_\mathrm{a} = 1.0 \times 10^{-4}$ is ten to the power $-4$, so its pKa is 4.0. The second acid has a pKa of 9.2. The first has the lower pKa, so it splits further and is the stronger acid. Its half point also sits at a lower pH, at 4.0 against 9.2.
:::

::: check chk:f2-14-ka-sense
Acid A has $K_\mathrm{a} = 1 \times 10^{-3}$ and acid B has $K_\mathrm{a} = 1 \times 10^{-6}$. Which splits further? Which has the lower pKa?
:::

::: check chk:f2-14-half-point
At the half point of a weak acid titration, why does the pH equal the pKa? Start from the expression for $K_\mathrm{a}$.
:::

::: check chk:f2-14-pka-order
Three acids have pKa values of 2.1, 4.7 and 9.9. Put them in order from strongest to weakest acid.
:::
