---
title: What it is not
---

A p value of 0.03 is read aloud in four wrong ways every day. People say it means the treatment has a 97 percent chance of working. They say there is a 3 percent chance the result was luck. They say the effect is large, or small, because the number is low. They say the result is settled, because it crossed the line. Each reading turns the p value into the answer to a question it was never asked. This section takes the four in turn, because a number you misread is worse than no number.

The root of the first two errors is one swap. The p value is the probability of your data, given that the treatment does nothing. People read it as the probability that the treatment does nothing, given your data. These two probabilities are not the same, and they can be far apart. Swapping the two sides of a conditional probability is a plain mistake of logic, and it has a plain example.

Think of a test for a rare disease that is positive in 99 of every 100 people who have the disease. The probability of a positive test, given the disease, is 0.99. It does not follow that a person with a positive test has a 0.99 chance of the disease. If the disease is rare, most positive tests come from the many healthy people, and the chance of disease given a positive test can be low. The two probabilities read in opposite directions. The p value is the first kind, the probability of the result given no effect. The thing people want is the second kind, the probability of no effect given the result, and the p value is not it [@cohen1994].

::: pitfall pit:f4-10-not-prob-null
A p value of 0.03 is not the probability that the treatment does nothing. It is the probability of a result at least this extreme if the treatment does nothing. To turn the first into the second you would need to know how likely the treatment was to work before you ran the test, and the p value holds no such thing. @sec:the-base-rate shows what that missing piece does.
:::

The second error, that the p value is the chance your result was luck, is the same swap worn differently. The p value already assumes the result was luck, in the sense that it assumes no real effect and asks how the data would then behave. It cannot also be the probability of that assumption. A small p value says the data would be an uncommon kind of luck if there were no effect. It does not say how probable it is that luck, and not a real effect, produced them.

::: pitfall pit:f4-10-not-chance
A p value is not the probability that your result was produced by chance. The calculation starts by supposing that chance, with no real effect, is what you have, and then measures how unusual the data would be under that supposing. A probability computed inside an assumption cannot measure the truth of the assumption.
:::

The third error treats the p value as a measure of size. It is not. The p value mixes two things that you should keep apart: how big the effect is, and how much data you have. A tiny effect of no importance can give a small p value if the sample is large enough, because a large sample pins down even a small gap well enough to rule out zero. A large and important effect can give a big p value if the sample is small, because a few measurements cannot rule out zero whatever the gap. So the p value answers how well the data rule out no effect, not how large the effect is. Those are two questions, and you need both.

::: example ex:f4-10-size-vs-p (A small p value and a small effect)
A trial of a blood-pressure drug on 20,000 people finds a mean drop of 0.3 millimetres of mercury, with a p value below 0.001. The p value is tiny, so the data rule out a drop of zero with ease. The effect is tiny too: a drop of 0.3 is far too small to matter to any patient. A second trial, on 20 people, finds a mean drop of 9 millimetres of mercury with a p value of 0.2. Here the effect could matter, but the small sample cannot rule out zero, so the p value is large. Read the two numbers together and you learn that the first effect is real but trivial, and the second is promising but unproven. The p value on its own would have pointed you the wrong way on both.
:::

This is why you report the size of the effect and its interval, from Chapter 8, beside the p value, never the p value by itself. The size says how much the treatment does. The interval says how well you have pinned it down. The p value says how well the data rule out no effect. Three questions, three numbers.

The fourth error is to read a p value as a verdict: below the line, the effect is real; above it, there is nothing. The next section draws that line and gives it its proper, narrow use. For now, hold that the line is a decision rule you choose, not a fact the data carry, and that a p value of 0.049 and a p value of 0.051 say almost the same thing about the data, whatever side of a line they fall.

::: check chk:f4-10-swap
A newspaper writes that a study with a p value of 0.01 shows the drug has a 99 percent chance of working. Name the swap the newspaper has made, and state in one sentence what the 0.01 does mean.
:::

::: check chk:f4-10-size
A study of 50,000 people finds that a food goes together with a 0.1 percent rise in a risk, with a p value of 0.0001. Explain how the p value can be so small while the effect is too small to change anyone's diet.
:::
