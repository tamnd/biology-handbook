---
title: Counting the passengers
---

Now the other count. How many bacteria do you carry? They live in many places, on the skin, in the mouth, in the stomach and the small intestine, but one place holds almost all of them: the large intestine, the colon. For every bacterium elsewhere there are many hundreds in the colon, so to a good approximation the bacteria you carry are the bacteria in your colon, and the count is an estimate of one organ [@senderfuchs2016]. This is the same move as the human cell count: find the one term that dominates and get it right.

The estimate is built from two numbers, a volume and a density, in the way of Chapter 3 and the rest of Part I. The colon holds a volume of packed content, and each millilitre of that content holds a known density of bacteria. Multiply the two and you have the count.

::: estimate est:f1-11-bacteria-count (How many bacteria in the colon?)
The colon holds about $V = \qty{0.4}{L}$ of content, which is $\qty{400}{mL}$ or about $\qty{400}{g}$. Each gram holds about $n = \qty{1e11}{}$ bacteria [@senderfuchs2016]. The count is
$$ N = V \times n \approx \qty{400}{g} \times \qty{1e11}{1/g} \approx 4 \times 10^{13}. $$
So you carry about $3.8 \times 10^{13}$ bacteria, close to 40 trillion. The density of about $10^{11}$ in each gram is one of the highest found anywhere for living cells: the colon is among the most crowded habitats on Earth.
:::

This is where the old ten to one claim went wrong, and the error is instructive. Luckey, in 1972, used the same method, a volume times a density, but took the volume of gut content as about a kilogram, more than twice the colon's real load, and applied the high colon density across more of the gut than deserves it [@luckey1972]. His density was about right. His volume was too large. A single term too big by a factor of two or three, multiplied through, lifted the count from about $4 \times 10^{13}$ to about $10^{14}$, and that one loose factor, passed along without its range, became the whole of the ten to one claim. Get the dominant term wrong by a factor of a few and the answer is wrong by a factor of a few, which is the whole risk of an estimate built on one big number.

@fig:f1-11-passengers draws where the passengers live. The colon is shaded dark and holds almost the whole count, about $3.8 \times 10^{13}$ in its 0.4 litres. The skin, the mouth, the stomach and the small intestine are shaded faintly, because together they hold only a small fraction of the total, a few per cent at most. The picture also gives the mass of all these bacteria, which matters for the next section's wrong ideas: about 0.2 kilograms, 200 grams, the weight of a small apple, not the kilogram or two often claimed.

::: figure fig:f1-11-passengers {fig=f1-11-passengers width=0.85 alt="A human body in outline with the gut drawn inside. The large intestine, the colon, is shaded dark and labelled about thirty-eight trillion bacteria in about four tenths of a litre. The mouth, stomach and small intestine are shaded faintly, and a label says that they and the skin together hold only a few per cent. A box to the side reads total bacterial mass about 0.2 kilograms. The picture shows that almost all the bacteria you carry live in one organ, the colon, and that they weigh only about two hundred grams in all."}
Where the passengers live. Almost all of your bacteria, about $3.8 \times 10^{13}$, are packed into the colon in about 0.4 litres of content at a density near $10^{11}$ in each gram. The skin, mouth, stomach and small intestine together hold only a few per cent. All of them weigh about 0.2 kilograms. Counts and mass from [@senderfuchs2016].
:::

The method here is the lesson, as much as the number. The bacteria count is an envelope estimate, a volume times a density, with each term known to about a factor of two. So the count itself is good to about a factor of two: close to $4 \times 10^{13}$, but it would be dishonest to write $3.84 \times 10^{13}$ as though the last digits were measured. The careful work of 2016 was not to count every cell, which is impossible, but to pin the two terms down with better data and to state the range honestly [@senderfuchs2016]. That is the difference between the 2016 count and the 1972 estimate: not a different method, but better numbers in the same method, with the error bars kept. @sec:the-ratio-is-about-one now sets this count beside the human cell count for the ratio.

::: check chk:f1-11-colon
Almost all your bacteria live in one organ. Which one, and why is it fair to treat the whole bacteria count as an estimate of that single organ?
:::

::: check chk:f1-11-where-wrong
Luckey's density was about right but his count came out at $10^{14}$, more than twice the modern figure. Which term in his estimate was too large, and by about how much?
:::
