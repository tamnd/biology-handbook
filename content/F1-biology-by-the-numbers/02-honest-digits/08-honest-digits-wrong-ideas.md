---
title: Wrong ideas to watch for
---

Each idea below is common, and each has a grain of sense in it. Say first what is wrong, and then read on.

::: misconception mis:f1-02-more-digits-better (A number with more digits is more accurate)
It is the other way round as often as not. Digits are only worth writing if the measurement earned them. The 37.2 trillion of @sec:the-number-in-the-news has three digits and is less honest than the one-digit 30 trillion, because the count was never known to three digits. More digits than the method supports is false precision: it claims knowledge that is not there. @sec:how-many-digits-are-real shows how to count the digits a number has earned.
:::

::: misconception mis:f1-02-calculator-truth (The digits on the calculator are all real)
A calculator divides \qty{25}{mm} by 277 sheets and shows 0.0902527. Only the first one or two of those digits mean anything; the rest are the machine working to its own ten places, not the ruler's two or three. The precision of an answer is set by the measurements that went in, not by the width of the screen. @sec:how-many-digits-are-real and @ex:f1-02-round-the-product show the weakest input setting the figures of the result.
:::

::: misconception mis:f1-02-range-is-ignorance (Giving a range means you do not know the answer)
A range is not a shrug; it is the answer, told in full. "Between $2 \times 10^{13}$ and $4 \times 10^{13}$ cells" is a strong, useful statement: it rules out three trillion and three hundred trillion and pins the count near thirty trillion. A bare point looks more confident but says less, because it hides how far it might be off. @sec:a-range-not-a-point makes the case.
:::

::: misconception mis:f1-02-rounding-lies (Rounding a number off is sloppy or dishonest)
Rounding to the digits you trust is the honest act; keeping the extra digits is the sloppy one. To round $3.496\ \mathrm{mm^2}$ to $\qty{3.5}{mm^2}$, when the inputs allow only two figures, is to report exactly what you know. To keep the "96" would be to report noise as if it were signal. The one rule is to round only at the end, not at each step, so that rounding errors do not pile up. @sec:how-many-digits-are-real sets out which digits you trust and when to round.
:::

::: misconception mis:f1-02-book-number-exact (A number copied from a textbook or a database is exact)
Every number in a book came from a measurement or an estimate with a width, even when the book prints it as a bare point with no range. The old "$10^{14}$ cells" and "ten bacteria to one" were printed for decades and were wrong. Before you trust a number to the digit, find where it came from and how it was got. @sec:honest-digits-across-scales sorts numbers by how many digits their source can support.
:::

::: misconception mis:f1-02-trailing-zeros (Trailing zeros never matter, and 300 means the same as 300.00)
The zeros you write change what you claim. A plain 300 claims one figure, "three hundreds, give or take"; $\qty{3.00e2}{}$ claims three, "three hundred to the nearest unit". They are different statements about how well the thing is known. Leading zeros, as in \qty{0.004}{m}, are different again: they only place the decimal point and count for nothing. @sec:how-many-digits-are-real sets out which zeros speak and which are silent.
:::
