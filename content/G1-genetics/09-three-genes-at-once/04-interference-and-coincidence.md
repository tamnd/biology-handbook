---
title: Interference and coincidence
---

Return to the gap from the last section. The map, built interval by interval, puts $a$ and $b$ 30 map units apart. Yet if you measure $a$ and $b$ as a pair, counting every offspring whose $a$ and $b$ alleles have come apart, you get less. The recombinants for $a$ and $b$ are the four single-crossover classes, because a single crossover in either interval separates the outer genes. The double crossovers are not among them: a crossover in both intervals puts $a$ and $b$ back together in their parental pairing. So
$$ r_{ab} = \frac{46 + 42 + 95 + 93}{1000} = \frac{276}{1000} = 0.276, $$
which is 27.6 map units, short of 30. The double crossovers have gone missing from the two-gene count. That is the first lesson: a two-gene distance between far genes is always a little short, because the double crossovers hide inside the parental classes. Summing the short intervals of a three-point cross recovers them, which is why a map built from short intervals is the truer one.

Now the deeper question. How many double crossovers should there be? If a crossover in region I had no effect on whether one happens in region II, the two would be independent events, and the chance of both would be the product of the two separate chances. Region I has recombination-frequency 0.10 and region II has 0.20, so the expected fraction of double crossovers would be
$$ 0.10 \times 0.20 = 0.02, $$
that is, 20 offspring in 1000. But we counted only 12. There are fewer double crossovers than independence predicts. A crossover in one interval has made a second crossover in the neighbouring interval less likely. This is interference.

::: definition def:interference (Interference)
**Interference** is the tendency of one crossover to lower the chance of another crossover close by. Because of it, double crossovers are rarer than they would be if crossovers fell independently along the chromosome. Interference is strongest for intervals that are close together and fades as they move apart. Hermann Muller first measured it in the fly [@muller1916].
:::

To put a number on interference, compare the double crossovers you saw with the number you expected under independence. That ratio is the coefficient of coincidence.

::: definition def:coefficient-of-coincidence (Coefficient of coincidence)
The **coefficient of coincidence** $c$ is the number of observed double crossovers divided by the number expected if crossovers in the two intervals were independent:
$$ c = \frac{\text{double crossovers observed}}{\text{double crossovers expected}}. $$
The expected number is the product of the two interval recombination-frequencies, times the total. Interference is $1 - c$. When $c = 1$ there is no interference; when $c = 0$ one crossover shuts out the other completely.
:::

Work it for our cross. The expected number of double crossovers is $0.10 \times 0.20 \times 1000 = 20$, and we observed 12, so
$$ c = \frac{12}{20} = 0.6, $$
and the interference is $1 - c = 0.4$. Read in words: only 60 per cent of the double crossovers that independence would give do appear, so a first crossover has removed 40 per cent of the second ones in the next interval. This also ties the numbers together. The missing double crossovers are the gap between 30 and 27.6: the two-gene distance is $r_{ab} = r_{1} + r_{2} - 2 c\, r_{1} r_{2} = 0.10 + 0.20 - 2(0.6)(0.02) = 0.276$, because each double crossover is lost twice over, once from each interval's recombinant count.

::: evidence ev:g1-09-fewer-doubles (Are crossovers independent, or does one block another?)
*Question.* If crossovers fell independently along the chromosome, the fraction of double crossovers would be the product of the two interval frequencies. Is it?

*Method.* Count the eight classes of a three-point cross. Take the two single-crossover pairs for the two intervals as the recombination-frequencies $r_{1}$ and $r_{2}$, and the two rarest classes as the observed double crossovers. Compare the observed doubles with $r_{1} r_{2}$ times the total [@muller1916].

*Observation.* In the worked cross, $r_{1} = 0.10$ and $r_{2} = 0.20$, so independence predicts $0.02 \times 1000 = 20$ double crossovers.

*Result.* Only 12 double crossovers appear, not 20. The coefficient of coincidence is $12 / 20 = 0.6$, so four in every ten expected double crossovers are missing.

*Rules out.* It rules out crossovers that fall independently of one another. Under independence $c$ would be 1 and the observed doubles would match the product. A value below 1 shows that a crossover in one interval lowers the chance of a crossover in the next.

*Open.* The count shows that interference happens and measures its size, but not why. What makes one crossover block another is a question about the physical pairing of chromosomes, taken up in Volume D10.
:::

Interference is real, and in most organisms over short distances it is strong. We do not derive its cause here. It comes from how the paired chromosomes are held and how a crossover in one place changes the strain along the pair; Volume D10 takes that up. For the three-point cross, interference is simply a number you can read off the counts, and the coefficient of coincidence is how you read it.

::: check chk:g1-09-coincidence
A three-point cross gives interval frequencies $r_{1} = 0.08$ and $r_{2} = 0.15$ among 2000 offspring, with 18 double crossovers. What number of double crossovers does independence predict? Find the coefficient of coincidence and the interference.
:::

::: check chk:g1-09-no-interference
What would the coefficient of coincidence be if crossovers were completely independent? What would it be if a crossover in region I made a crossover in region II impossible? Say what each case means for the double-crossover classes.
:::
