---
title: Comparing spreads
---

A standard deviation carries units, and that makes it hard to compare across groups measured on different scales. Take a litter of mice with a mean mass of \qty{25}{g} and a standard deviation of \qty{3}{g}, and a herd of elephants with a mean mass of \qty{4000}{kg} and a standard deviation of \qty{480}{kg}. Which group is the more varied? The elephants have the larger standard deviation by far, 480 kilograms against three grams, yet it would be odd to say the elephants vary more, because a large animal has large everything, including a large spread. You are comparing a spread measured in grams with a spread measured in kilograms, on bodies that differ a hundred thousand fold in mass. The raw standard deviations cannot answer the question.

The fix is to measure the spread as a fraction of the mean. Divide the standard deviation by the mean, and the units cancel, leaving a pure number that says how large the spread is next to the thing being measured. This is the coefficient of variation. For the mice it is $\qty{3}{g} / \qty{25}{g} = 0.12$, and for the elephants it is $\qty{480}{kg} / \qty{4000}{kg} = 0.12$. Written as a percentage, each group has a coefficient of variation of 12 per cent. On this fair footing the two groups are equally varied: in each, a typical animal sits about a tenth of the mean away from it. The elephants only looked more varied because they are larger.

::: definition def:f4-07-coefficient-of-variation (The coefficient of variation)
The **coefficient of variation** is the standard deviation divided by the mean, $s / \bar{x}$, often given as a percentage. Because the units cancel, it is a pure number, and it lets you compare the spread of two groups measured on different scales or in different units.
:::

The coefficient of variation earns its keep whenever the things you compare sit at different sizes. It lets you ask whether the mass of an organ varies more than the mass of the whole body, whether a gene is switched on more steadily than another, or whether a method of measuring is more consistent at high readings than at low ones. In each case the raw standard deviation would be swamped by the difference in scale, and the ratio to the mean strips that away. It is the standard way to say which of two quantities, at different sizes, is the more tightly held.

::: check chk:f4-07-cv-compare
A sample of newborn mice has a mean mass of \qty{1.5}{g} and a standard deviation of \qty{0.3}{g}. A sample of adult mice has a mean mass of \qty{25}{g} and a standard deviation of \qty{3}{g}. Work out the coefficient of variation for each, and say which stage of life has the more varied mass relative to its size.
:::

The coefficient of variation has its limits, and they are worth naming. It needs a mean that is firmly positive and measured on a true scale with a real zero, so it suits masses, lengths and counts but not a quantity such as temperature in degrees Celsius, whose zero is a matter of choice. When the mean sits near zero the ratio blows up and means little. And like every summary it hides the shape of the spread; two groups with the same coefficient of variation can still differ in whether their scatter is even or lopsided. Used on the quantities it suits, though, it is the plain answer to a plain question: set against how large the things are, which group varies more?

::: check chk:f4-07-cv-limits
Give one quantity for which the coefficient of variation would not be a sensible measure of spread, and say why. Then give one pair of quantities, at different sizes, for which it would be the right way to compare how varied they are.
:::
