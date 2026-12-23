---
title: The half-life
---

A first-order reaction eats a fixed fraction of what is left in each second. That gives it a property so useful that it has its own name. Start with some amount of reactant and time how long it takes for half of it to be used up. Then time how long it takes for half of what remains to go. You find the two times are equal. The reaction takes the same time to fall from full to half as it takes to fall from half to a quarter, and the same again from a quarter to an eighth. That fixed time is the half-life.

::: definition def:f2-12-half-life (Half-life) {lean="none: a term of chemistry, not a statement of mathematics"}
The **half-life** of a reactant, written $t_{1/2}$, is the time for its concentration to fall to half. For a first-order reaction the half-life is the same at every stage, whatever the starting amount, and it is set by the rate constant and nothing else:
$$ t_{1/2} = \frac{\ln 2}{k} \approx \frac{0.693}{k}. $$
A large rate constant gives a short half-life, a fast reaction; a small rate constant gives a long one.
:::

What matters is that the half-life of a first-order reaction does not depend on how much you start with. A full bottle and a half-full bottle of the same thing take the same time to lose half. @fig:f2-12-half-life-curve shows why: the curve falls by the same fraction in each equal step of time, so it crosses a half, then a quarter, then an eighth at evenly spaced times.

::: figure fig:f2-12-half-life-curve {fig=f2-12-half-life-curve width=0.85 alt="A falling curve of concentration against time for a first-order reaction. The vertical axis is marked with the fractions one, one half, one quarter and one eighth of the starting concentration. Dotted lines drop from the curve to the time axis at these fractions. The gaps along the time axis between them are all equal, each marked one half-life. The curve never quite reaches zero. A note says every half-life cuts what remains in half."}
A first-order decay. Each step down by a half takes the same time, the half-life $t_{1/2}$. After one half-life, half is left; after two, a quarter; after three, an eighth. The equal spacing along the time axis is the mark of a first-order reaction. The curve approaches zero but never reaches it.
:::

After $n$ half-lives the fraction left is $1/2^n$: a half, a quarter, an eighth, a sixteenth, and so on. After ten half-lives only about a thousandth remains, because $2^{10} = 1024$. A few half-lives leave almost nothing.

::: example ex:f2-12-half-life-number (From rate constant to half-life)
A first-order reaction has a rate constant $k = \qty{0.0231}{s^{-1}}$. Its half-life is
$$ t_{1/2} = \frac{0.693}{\qty{0.0231}{s^{-1}}} = \qty{30}{s}. $$
So half of the reactant is gone in \qty{30}{s}, three quarters in \qty{60}{s}, and seven eighths in \qty{90}{s}. To get below a hundredth you wait about seven half-lives, a little over three minutes, because $2^7 = 128$.
:::

This idea reaches far beyond the kitchen. The decay of a radioactive element is first order, and its half-life is how geologists date rock and how carbon dating works. The clearance of a medicine from the blood is often close to first order. A drug then has a half-life that tells a doctor how often to give a dose; the full treatment is in Volume H2. The same simple law covers milk going sour, a drug wearing off and a rock ticking down over millions of years. The common thread is first-order kinetics: a fixed fraction lost in each equal step of time.

::: check chk:f2-12-three-halves
A first-order reaction has a half-life of \qty{20}{min}. What fraction of the reactant is left after \qty{60}{min}?
:::

::: check chk:f2-12-amount-independent
Two beakers hold the same reaction, one full and one half-full. Which loses half of its reactant first, or do they take the same time? Say why.
:::

::: check chk:f2-12-k-from-half
A first-order reaction has a half-life of \qty{10}{s}. Is its rate constant larger or smaller than one with a half-life of \qty{100}{s}? Say which is the faster reaction.
:::
