---
title: Wrong ideas to watch for
---

Each idea below comes from a person who thought about it. Say first what is wrong with it, and then read on.

::: misconception mis:f6-02-equals (The sign = says that two sides are equal)
In mathematics it does. In a program it is an order: work out the right side, then put the result into the box on the left. So `eggs = eggs - 1` makes sense, and it means that one egg is gone. To ask whether two things are equal you write `==`, and the answer is `true` or `false` (@sec:a-mass-in-a-named-box).
:::

::: misconception mis:f6-02-linked (Two boxes stay linked)
After `chicks := eggs` many people expect that `chicks` follows when `eggs` changes. It does not. The machine copied the value once, at that moment, and then forgot where it came from. A box for a number knows nothing of other boxes. You test it in the first exercise (@sec:a-mass-in-a-named-box).
:::

::: misconception mis:f6-02-runs-right (If the machine calculated it, the number is right)
A share of 0 for a dish full of seedlings, five kilograms of sugar for a cup, a count of bacteria below zero: each came from a program that ran without a message. The compiler checks types. It cannot check a unit, or whether you have ever seen an elephant in a flask. You do that: what is the unit, and can the answer be true? (@sec:the-unit-in-the-name.)
:::

::: misconception mis:f6-02-more-digits (More digits mean a better number)
The machine printed `0.30000000000000004`, with 17 digits, and the first is the only one that the pipette stands for. The digits of the output come from the box, and the quality of the number comes from the measurement. Print what you measured and no more (@sec:text-in-a-program).
:::

::: misconception mis:f6-02-floats-bad (Because 0.1 is not exact, a machine is no good for science)
The error of a `float64` is about one part in $10^{16}$, and no laboratory has a balance like that. You have to know one thing about it: ask whether two measured numbers are close, and not whether they are equal (@sec:why-a-tenth-surprises-you).
:::
