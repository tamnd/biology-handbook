---
title: From atoms to years
---

The Harvard Mineralogical Museum keeps more than half of one crystal of zircon that weighed 238 grams, about as much as a large apple. It came from Kuehl Lake in Ontario, Canada, and it has the number 91500. When a laboratory builds a new machine for dates, it measures a chip of this crystal first and looks whether the right number comes out [@wiedenbeck1995].

What is the right number? In zircon 91500 there are 0.17917 atoms of lead-206 for each atom of uranium-238. One half-life would give 1 for each, so the crystal is younger than 4,468 million years. How much younger? Fill in a table.

## A table before a formula

In 500 million years, 7.46 percent of the uranium-238 atoms decay, and 92.54 percent are left. Begin with 1,000 atoms, multiply by 0.9254 at each step, and take the lead as what is missing.

| Age in million years | Uranium left | Lead made | Lead for each uranium |
| --- | --- | --- | --- |
| 0 | 1,000 | 0 | 0 |
| 500 | 925 | 75 | 0.081 |
| 1,000 | 856 | 144 | 0.168 |
| 1,500 | 792 | 208 | 0.262 |
| 2,000 | 733 | 267 | 0.364 |

The ratio 0.179 stands between the rows for 1,000 and 1,500, near the first. The step from 0.168 to 0.262 is 0.094 wide, and 0.179 lies 0.011 above its lower end, which is 12 percent of the way. So the age is about 1,000 plus 12 percent of 500, or 1,060 million years. You have dated a crystal with a pencil. Had you begun with 7,000 atoms, the last column would be the same. That is why the unknown number at the start does no harm.

## The same table as a formula

One formula does all steps at once. Call the uranium, which decays, the *parent*, and the lead, which comes from it, the *daughter*. In each equal step of time the parent keeps the same share. A quantity that does this falls along a curve that you know from other places, the [[exponential-decay>]]. With $P_0$ atoms at the start, $P$ atoms are left after the time $t$, and $P = P_0 \mathrm{e}^{-\lambda t}$. The number $\mathrm{e}$ is about 2.718, and $\ln$ is the logarithm that undoes it: $\ln(\mathrm{e}^{x}) = x$. @fig:e4-01-decay-curve shows both kinds of atom.

::: figure fig:e4-01-decay-curve {fig=e4-01-decay-curve width=1 alt="A graph of atoms, from 0 to 1,000, against time, from 0 to 10 billion years. The curve for uranium-238 falls from 1,000, steeply first and then less so. The dashed curve for lead-206 rises from 0 as its mirror image. They cross at 500 atoms, marked one half-life. An upright line marked zircon 91500 stands near 1 billion years."}
What becomes of 1,000 atoms of uranium-238. Where the curves cross, the crystal has one lead atom for each uranium atom. The upright line stands at the age of zircon 91500, with 848 uranium atoms and 152 lead atoms.
:::

::: proposition prop:e4-01-age-formula (The age of a closed crystal)
Let $\lambda > 0$ and $P_0 > 0$. A crystal starts with $P_0$ parent atoms and no daughter atoms. After the time $t$ it has $P(t) = P_0 \mathrm{e}^{-\lambda t}$ parent atoms and $D(t) = P_0 - P(t)$ daughter atoms, and nothing else enters or leaves it. Then for each $t \ge 0$
$$ t = \frac{1}{\lambda} \ln\left(1 + \frac{D}{P}\right). $$
:::

::: proof
The parent and the daughter atoms together are the atoms of the start, so $P + D = P_0$. Divide by $P$, which is above 0: $1 + D/P = P_0/P$. Since $P = P_0 \mathrm{e}^{-\lambda t}$, the right side is $\mathrm{e}^{\lambda t}$, and $P_0$ has cancelled. Take the logarithm of both sides: $\ln(1 + D/P) = \lambda t$. Divide by $\lambda$.
:::

Test a new formula with a case that you know. For a crystal with no lead, $D/P = 0$, and $\ln 1 = 0$, so the age is 0. For $D/P = 1$ the age is $\ln 2/\lambda$, one half-life.

::: example ex:e4-01-zircon-91500 (The age of zircon 91500)
The measured ratio is 0.17917 [@wiedenbeck1995], and the decay constant is $1.55125 \times 10^{-10}$ for each year.
$$ \frac{\ln(1 + 0.17917)}{1.55125 \times 10^{-10}} = \frac{0.16481}{1.55125 \times 10^{-10}} \approx 1.0624 \times 10^{9} \text{ years.} $$
The crystal is 1,062.4 million years old. The published age from the same ratio is the same, with a range of 0.4 million. The pencil gave 1,060.
:::

::: definition def:e4-01-radiometric-dating (Radiometric dating) {lean="none: a definition of a method; its formula is the proposition of this section"}
**Radiometric dating** is the finding of an age from the amounts of a radioactive parent and its daughter in a sample, with the decay constant of the parent. It has two conditions: the amount of daughter at the start is known, and since then nothing has entered or left the sample.
:::

Read the two conditions twice. The formula cannot fail, for it is arithmetic. The conditions are statements about a stone, and they can. A zircon fits the first one well, since it shuts out lead when it grows. The little lead that gets in all the same can be found out: natural lead always contains some lead-204, which no decay makes, so lead-204 betrays the stranger. The second condition is the weak spot, and the next section is about it.

And how are atoms counted? A machine for [[mass-spectrometry>]] tears atoms from the crystal, gives them an electric charge and sends them through a magnet, which bends the light ones more than the heavy ones. One way is to dissolve a whole grain in acid, which gives the smallest range. Another is to shoot a thin beam at a spot 20 thousandths of a millimetre wide, which gives a larger range and keeps the rest of the crystal.

The same formula works for other parents. Potassium-40 turns into argon-40 and is used for volcanic rock. Carbon-14 in wood and bone has a half-life of only 5,700 years [@nubase2020], so after some 50,000 years too little is left to count. A clock must fit its task.

::: check chk:e4-01-lead-ten
A crystal has 10 lead-206 atoms for each 100 uranium-238 atoms. Give its age, first from the table and then from the formula.
:::

::: check chk:e4-01-which-condition
A zircon was heated, and part of its lead leaked out. Is the age from the formula too high or too low? Which of the two conditions failed?
:::
