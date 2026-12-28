---
title: The Henderson-Hasselbalch equation
---

So far the story has been in words: the pair holds the pH, and the pH follows the ratio of the two partners. Now we put a number on it. The result is one short equation that gives the pH of any buffer from two things: the strength of its weak acid, and the ratio of base to acid in the mixture. It is the most used equation in all of practical acid-base chemistry.

Start from the balance of the weak acid, from Chapter 14. The weak acid $\mathrm{HA}$ sits in the balance
$$ \mathrm{HA} \rightleftharpoons \mathrm{H^+} + \mathrm{A^-}, $$
with an equilibrium constant that measures how readily it lets a hydrogen ion go. For an acid this constant is written $K_\mathrm{a}$, the acid dissociation constant:
$$ K_\mathrm{a} = \frac{[\mathrm{H^+}]\,[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
A small $K_\mathrm{a}$ means a weak acid, one that holds most of its hydrogen ions. As in Chapter 14, we take its negative logarithm and call it $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$, so a weak acid has a large $\mathrm{p}K_\mathrm{a}$.

Now rearrange the constant to put the hydrogen ions on their own:
$$ [\mathrm{H^+}] = K_\mathrm{a}\,\frac{[\mathrm{HA}]}{[\mathrm{A^-}]}. $$
This already tells the whole story in rough form. The hydrogen ions, and so the acidity, are set by the acid strength $K_\mathrm{a}$ times the ratio of acid to base. Take the negative logarithm of both sides, and use $\mathrm{pH} = -\log_{10}[\mathrm{H^+}]$. The product becomes a sum, and the ratio flips when its logarithm changes sign:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}. $$
This is the equation we want.

::: definition def:f2-15-henderson-hasselbalch (The Henderson-Hasselbalch equation) {lean="none: a term of chemistry, not a statement of mathematics"}
For a buffer of a weak acid $\mathrm{HA}$ and its conjugate base $\mathrm{A^-}$, the **Henderson-Hasselbalch equation** gives the pH:
$$ \mathrm{pH} = \mathrm{p}K_\mathrm{a} + \log_{10}\frac{[\mathrm{A^-}]}{[\mathrm{HA}]}. $$ {#eq:f2-15-hh}
Here $\mathrm{p}K_\mathrm{a} = -\log_{10} K_\mathrm{a}$ measures the strength of the weak acid, and $[\mathrm{A^-}]/[\mathrm{HA}]$ is the ratio of base to acid in the mixture. The pH of a buffer depends only on these two things, not on how much water the buffer is made up in.
:::

Read @eq:f2-15-hh at three ratios, drawn in @fig:f2-15-henderson-hasselbalch.

- When base equals acid, $[\mathrm{A^-}] = [\mathrm{HA}]$, the ratio is 1 and its logarithm is 0. So $\mathrm{pH} = \mathrm{p}K_\mathrm{a}$. The half-filled buffer sits exactly at the pKa of its acid.
- When the base is ten times the acid, the ratio is 10 and its logarithm is 1. So $\mathrm{pH} = \mathrm{p}K_\mathrm{a} + 1$, one step more basic.
- When the acid is ten times the base, the ratio is one tenth and its logarithm is minus 1. So $\mathrm{pH} = \mathrm{p}K_\mathrm{a} - 1$, one step more acidic.

::: figure fig:f2-15-henderson-hasselbalch {fig=f2-15-henderson-hasselbalch width=0.85 alt="A graph with an upright pH scale, the point pKa marked in the middle, and the fraction that is base along the bottom. Three mixtures are drawn beside it. At the middle, where base equals acid in a one to one ratio, the pH equals pKa. One step up, where base is ten times the acid in a ten to one ratio, the pH is pKa plus one. One step down, where acid is ten times the base in a one to ten ratio, the pH is pKa minus one. A curve links the fraction to the pH, gentle near the middle and steep at the ends."}
The Henderson-Hasselbalch equation read off a scale. When the two partners are equal, the pH equals the pKa of the acid. A tenfold excess of base raises the pH by one step; a tenfold excess of acid lowers it by one step. Because the pH follows the logarithm of the ratio, a large change in the ratio gives only a small change in the pH. That gentleness is what makes a buffer steady.
:::

The last point matters most for a buffer. The pH follows the logarithm of the ratio, not the ratio itself. To move the pH by one whole step you must change the ratio by a factor of ten. So a splash of acid, which changes the ratio only a little, changes the pH hardly at all. Work a case to see how small the move is.

::: example ex:f2-15-acetate (The pH of an acetate buffer)
Acetic acid has $\mathrm{p}K_\mathrm{a} = 4.76$ [@flowers2019]. You make a buffer with the acetate ion at $[\mathrm{A^-}] = \qty{0.050}{mol/L}$ and acetic acid at $[\mathrm{HA}] = \qty{0.100}{mol/L}$. The ratio of base to acid is
$$ \frac{[\mathrm{A^-}]}{[\mathrm{HA}]} = \frac{0.050}{0.100} = 0.50. $$
Put it into @eq:f2-15-hh, with $\log_{10} 0.50 = -0.30$:
$$ \mathrm{pH} = 4.76 + \log_{10} 0.50 = 4.76 - 0.30 = 4.46. $$
So this buffer holds pH 4.46. To raise it to the pKa of 4.76 you would add base until the two partners are equal. To raise it a whole step above the pKa, to 5.76, you would need ten times as much base as acid.
:::

A little history. Lawrence Henderson reached this relation in 1908, working on the carbonic acid of blood, though he wrote it in terms of hydrogen ions, not pH [@henderson1908]. The pH scale was new then; Soren Sorensen had set it out only a few years before. In 1916 Karl Hasselbalch rewrote Henderson's relation in the logarithmic form above, with pH on the left, which is why we join the two names [@hasselbalch1916]. The equation they gave is still the first tool a chemist or a physiologist reaches for when a pH must be held.

::: check chk:f2-15-equal-pair
A buffer holds its weak acid and its conjugate base in equal amounts. Using @eq:f2-15-hh, what is its pH in terms of the pKa? Why?
:::

::: check chk:f2-15-ratio-ten
A buffer is made so that the conjugate base is ten times the weak acid. Its acid has $\mathrm{p}K_\mathrm{a} = 7.2$. Find the pH.
:::

::: check chk:f2-15-which-stronger
Buffer A uses an acid of $\mathrm{p}K_\mathrm{a} = 4.8$ and buffer B an acid of $\mathrm{p}K_\mathrm{a} = 9.2$, each with its partners in equal amounts. Which buffer holds the more acidic pH, and what is each pH?
:::
