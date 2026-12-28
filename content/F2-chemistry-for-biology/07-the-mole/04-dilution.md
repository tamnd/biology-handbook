---
title: Dilution
---

A laboratory rarely keeps a separate bottle for every concentration it needs. It keeps one strong stock solution and waters it down to the strength of the moment. A doctor does the same with a concentrated medicine, and you do it at home when you make squash from cordial. Watering a solution down is called dilution, and it follows one simple rule.

::: definition def:f2-07-dilution (Dilution)
**Dilution** is the adding of more solvent, usually water, to a solution to lower its concentration. When you dilute a solution, you add solvent but no more of the dissolved substance. The amount of the substance does not change. Only the volume grows, so the concentration falls.
:::

The idea is in the last two sentences. Pouring in water adds no salt and no sugar. The particles already in the beaker are the only ones there, before and after. @fig:f2-07-dilution shows this: the count of particles is the same in the small beaker and the large one, and only the spread has changed.

::: figure fig:f2-07-dilution {fig=f2-07-dilution width=0.95 alt="On the left, a small beaker holds twelve particles close together, labelled high concentration in a small volume. A wide arrow points right, labelled add water. On the right, a larger beaker holds the same twelve particles spread out, labelled low concentration in a larger volume. The count of particles is the same in both; only the volume has grown, so the concentration has fallen."}
Dilution keeps the particles and adds volume. Twelve particles sit crowded in a small volume on the left. The same twelve are spread through a larger volume on the right. No particle was added or removed, so the amount is fixed; the concentration drops because the volume rose.
:::

Because the amount stays fixed, the amount before dilution equals the amount after. The amount is the concentration times the volume, $n = cV$ from @eq:f2-07-conc. So the concentration times the volume is the same before and after:
$$ c_1 V_1 = c_2 V_2. $$ {#eq:f2-07-dilution}
Here $c_1$ and $V_1$ are the concentration and volume you start with, and $c_2$ and $V_2$ the ones you end with. Given any three, you can find the fourth. The worked case below makes a weak solution from a strong one.

::: example ex:f2-07-dilute (Watering down a stock solution)
You have a stock solution at $c_1 = \qty{1}{mol/L}$. You want $V_2 = \qty{100}{mL}$ of a weaker solution at $c_2 = \qty{0.10}{mol/L}$. Rearrange @eq:f2-07-dilution for the volume of stock to take:
$$ V_1 = \frac{c_2 V_2}{c_1} = \qty{10}{mL}. $$
So you measure \qty{10}{mL} of the stock, pour it into a measuring cylinder, and add water up to the \qty{100}{mL} mark. The solution is now ten times weaker than the stock.
:::

This answers your second prediction. You poured \qty{10}{mL} of strong cordial into a jug and topped it to \qty{100}{mL}. There is exactly as much sugar in the jug as there was in the \qty{10}{mL}: not one molecule has gone. What changed is the volume, and so the concentration, which is now ten times lower. The drink tastes weaker because each mouthful carries fewer sugar molecules, not because any sugar left.

## Serial dilution

Sometimes you need a solution thousands or millions of times weaker than your stock. You cannot measure a millionth of a litre by eye. The trick is to dilute in steps, each step by the same small factor, and let the factors multiply. This is a serial dilution, and @fig:f2-07-serial-dilution shows it.

::: figure fig:f2-07-serial-dilution {fig=f2-07-serial-dilution width=0.95 alt="A row of five test tubes. The first, labelled stock, holds a deeply coloured dye at concentration c. Each tube to the right is paler than the one before, because each arrow to the next tube stands for 1 part taken into 9 parts of water, as a note below says. The tubes are marked c, c over 10, c over 100, c over 1000 and c over 10000. The colour fades by a factor of ten at each step, so after five tubes it is one ten-thousandth of the start."}
A serial dilution, tenfold at each step. You take one part of a tube into nine parts of water, mix, and repeat. Each step divides the concentration by ten, so four steps divide it by ten thousand. Biologists use this to reach the low concentrations at which they count cells or test a drug.
:::

Serial dilution is a workhorse of biology. It sets the doses in a test of a drug, the counts in a plate of bacteria, and the standards that calibrate a measurement. Each tube is a known factor weaker than the last, so a long chain reaches a tiny concentration with measurements you can trust at every step.

## A word on safety

Dilution at home is safe only with safe materials. Use salt, sugar, food colouring and clean water, as this chapter does. Never mix household cleaning products together, and never dilute one with another. Bleach mixed with an acid cleaner, such as a limescale remover, or with ammonia, gives off a poisonous gas that can harm your lungs within seconds. Dilute a cleaner only with plain water, only if its label tells you to, and work where there is fresh air.

::: check chk:f2-07-dilute-factor
You take \qty{5}{mL} of a stock and add water to make \qty{50}{mL}. By what factor have you diluted it?
:::

::: check chk:f2-07-serial-steps
A serial dilution divides the concentration by ten at each step. How many steps bring a stock down to one millionth of its concentration?
:::
