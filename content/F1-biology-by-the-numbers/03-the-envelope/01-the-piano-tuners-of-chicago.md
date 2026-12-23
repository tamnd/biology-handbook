---
title: The piano tuners of Chicago
---

The question looks impossible at first. How many piano tuners work in Chicago? You are not a musician, you have never counted a piano, and there is no table to read. The trap is to feel that because you know nothing exact, you know nothing at all. You know a great deal: roughly how many people live in a large city, roughly how common a piano is, roughly how much work one person can do in a day. None of these is exact, but each is good to a factor of a few, and that is enough. The skill is to chain such rough facts together so the uncertainties stay small while the answer takes shape.

::: definition def:f1-03-fermi-estimate (Fermi estimate)
A **Fermi estimate** is a rough value for a quantity nobody has measured, reached by splitting it into factors that each have a sensible guess and multiplying the guesses together. It aims to fix the [[order-of-magnitude]] of the answer, the power of ten, and not its exact digits. It is named for Enrico Fermi, who was known for reaching sound numbers this way from almost no data [@weinstein2008].
:::

Watch the method work on the pianos. The chain goes from a number you are sure of, the people in the city, to the number you want, the tuners, through a few steps that each shrink or stretch the count by a believable factor. Each arrow is one guess.

::: estimate est:f1-03-piano-tuners (The piano tuners of Chicago)
Start from the people. Chicago holds about $\qty{3e6}{}$ people. Households hold about three people each, so the number of households is about a million. About one household in thirty owns a piano, so the number of pianos is
$$ N_\mathrm{piano} = \qty{3e6}{} \times \frac{1}{3} \times \frac{1}{30} \approx 3 \times 10^{4}, $$
about thirty thousand. Now the work. A piano is tuned about once a year, so there are about thirty thousand tunings to do each year. One tuner does a few pianos a day over perhaps two hundred working days, which is about a thousand pianos a year. So the number of tuners is
$$ N_\mathrm{tuner} = 3 \times 10^{4} \times \frac{1}{1000} = 30. $$
The answer is a few tens of tuners. It is certainly not three, and certainly not three thousand. Every factor was a rough guess, yet the product lands firmly on one rung of the ladder, and that rung is the answer the question wanted.
:::

Notice what the estimate claims and what it does not. It does not claim that there are exactly thirty tuners; the true number might be twenty or sixty. It claims the order of magnitude, tens rather than hundreds or ones, and on that it is strong. This is the general shape of a Fermi estimate: a firm power of ten, a loose leading digit, and no pretence of a second. It is the same honest knowledge you met in Chapter 2, now reached by guessing rather than by measuring.

Why does chaining rough guesses not pile up into a useless answer? Because the errors tend to point in different directions and partly cancel. If you guessed a little high on the pianos per household, you may have guessed a little low on the pianos per tuner, and the two slips pull the product back towards the truth. A single wild factor can still spoil an estimate, which is why the next sections take care over each one. But a handful of honest factors, each good to a factor of a few, multiply to an answer good to a factor of several, which is one rung of the ladder. That is usually all you need to make a decision or to check a claim.

The method is not a trick for pianos. It is the way a scientist meets any quantity that has not been measured, or checks one that has. @fig:f1-03-factor-tree shows the same chain drawn as a tree of factors, and the rest of the chapter turns the loose steps above into a careful craft.

::: check chk:f1-03-why-not-look-up
A classmate says the piano-tuner estimate is pointless, because you could look the number up. Give two reasons a scientist values the estimate even when the true figure is available.
:::

::: check chk:f1-03-piano-sanity
Suppose you had reached "about three thousand tuners" instead of thirty. Which single factor in the chain would you most suspect of being wrong by a large amount, and how would you check it?
:::
