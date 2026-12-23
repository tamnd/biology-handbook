---
title: The pH scale
---

The hydrogen ion concentration of a living cell is about $0.00000004$ moles per litre. In the human stomach it is about $0.01$. These numbers are hard to write, hard to read, and hard to compare. They also cover a vast range: from one solution to another the hydrogen ion concentration spans more than a million million fold. Soren Sorensen met this problem in the Carlsberg brewery in 1909 and fixed it with a single idea. Do not report the concentration. Report its logarithm, with a minus sign in front to make the common values positive. He called the result pH [@sorensen1909]. It is the measure we still use.

## A logarithm turns a huge range into a short ladder

The pH is the negative logarithm, to base ten, of the hydrogen ion concentration in moles per litre:
$$ \mathrm{pH} = -\log_{10}[\mathrm{H^+}]. $$
The logarithm answers one question: ten to what power gives this number? A hydrogen ion concentration of $10^{-2}$ gives a pH of 2. A concentration of $10^{-7}$ gives a pH of 7. The awkward string of zeros becomes a small whole number. @fig:f2-14-ph-scale sets the common solutions on the scale.

::: figure fig:f2-14-ph-scale {fig=f2-14-ph-scale width=1.0 alt="A horizontal pH scale running from 0 on the left to 14 on the right, with every whole number marked. The left end is labelled acidic and the right end basic, with neutral marked at 7 in the middle. Common solutions sit at their pH: stomach acid near 2, lemon juice near 2, vinegar near 3, black coffee near 5, pure water at 7, blood at 7.4, baking soda solution near 9, and household ammonia near 11. Below the scale a note reads each step of one pH unit is a ten times change in hydrogen ions."}
The pH scale. Low pH is acidic, high pH is basic, and pure water sits at 7, the neutral point found in @sec:water-splits-itself. Each step of one unit is a ten times change in the hydrogen ion concentration.
:::

::: definition def:f2-14-ph (pH) {lean="none: a term of chemistry, not a statement of mathematics"}
The **pH** of a solution is the negative base-ten logarithm of its hydrogen ion concentration in moles per litre, $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$. A low pH means many hydrogen ions and an acidic solution. A high pH means few hydrogen ions and a basic solution. Pure water at 25 degrees Celsius has a pH of 7, the neutral point.
:::

## Each step is a factor of ten

The minus sign and the logarithm together hide a trap for the eye. The pH numbers step by one, but the hydrogen ions behind them step by ten. A solution at pH 4 has ten times as many hydrogen ions as a solution at pH 5. A solution at pH 3 has a hundred times as many as one at pH 5, because two steps mean ten times ten. This is the answer to the question raised in the chapter opening. One step of pH is not a small change. It is a ten times change in the acid.

::: example ex:f2-14-ph-step (How much stronger is stomach acid than coffee?)
Stomach acid sits near pH 2. Black coffee sits near pH 5. How many times more hydrogen ions does stomach acid hold?

The gap is $5 - 2 = 3$ pH units. Each unit is a factor of ten, so three units is $10 \times 10 \times 10 = 1000$. Stomach acid holds about a thousand times more hydrogen ions than black coffee, though on the scale they look only three marks apart.
:::

## The base side has its own measure

The ion product of @sec:water-splits-itself ties the hydroxide ions to the hydrogen ions, so the base side needs no separate scale, but it has a handy one. The pOH is the negative logarithm of the hydroxide ion concentration, $\mathrm{pOH} = -\log_{10}[\mathrm{OH^-}]$. Take the logarithm of $K_\mathrm{w} = [\mathrm{H^+}][\mathrm{OH^-}] = 10^{-14}$ and the two measures add to a constant:
$$ \mathrm{pH} + \mathrm{pOH} = 14 \quad \text{at } 25\,\unit{°C}. $$
So a basic solution at pOH 2 is at pH 12. You rarely need pOH, but it shows that the acid scale and the base scale are two readings of one balance, not two separate things.

::: check chk:f2-14-ph-from-conc
A solution has $[\mathrm{H^+}] = 1.0 \times 10^{-3}\,\unit{mol/L}$. What is its pH? Is it acidic or basic?
:::

::: check chk:f2-14-ph-gap
One solution is at pH 6 and another at pH 9. Which holds more hydrogen ions, and how many times more?
:::

::: check chk:f2-14-poh
A cleaning solution has a pH of 12. What is its pOH, and what is its hydroxide ion concentration?
:::
