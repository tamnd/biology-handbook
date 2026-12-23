---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Give numbers to two or three figures, keep expected numbers unrounded, and for every test state the null hypothesis, the degrees of freedom and the critical value before the verdict.

::: exercise exr:g1-03-which-rule {level=1 kind=context}
For each outcome of a cross, say whether you reach its chance by the product rule, the sum rule, or both, and why.

1. A seed from a selfed hybrid is wrinkled (needs the wrinkled factor from both parents).
2. A seed from a selfed hybrid looks round (it is either round-breeding or a hybrid).
3. A seed from a selfed two-gene hybrid is both wrinkled and green.
:::

::: exercise exr:g1-03-two-coins {level=1 kind=computation}
You toss two fair coins.

1. What is the chance of two heads, and which rule gives it?
2. What is the chance of at least one head? Find it from the chance of no head.
3. A seed from a selfed hybrid is wrinkled with the same chance as two heads. What is that chance?
:::

::: exercise exr:g1-03-expected-480 {level=1 kind=computation}
A cross gives 480 offspring in all.

1. For a three-to-one ratio, work out the expected number of each of the two classes.
2. For a 9 : 3 : 3 : 1 ratio, work out the expected number of each of the four classes.
3. Check that each set of expected numbers adds to 480.
:::

::: exercise exr:g1-03-null-state {level=1 kind=context}
A grower sets out to test whether a cross follows a 9 : 3 : 3 : 1 ratio.

1. State the null hypothesis in one sentence.
2. Can the test prove the null hypothesis true? Say why or why not.
3. What are the two possible verdicts of the test?
:::

::: exercise exr:g1-03-dof {level=1 kind=context}
Give the degrees of freedom for a goodness-of-fit test of each cross, and say in one line where the number comes from.

1. A two-class cross in the ratio 3 : 1.
2. A three-class cross in the ratio 1 : 2 : 1.
3. A four-class cross in the ratio 9 : 3 : 3 : 1.
:::

::: exercise exr:g1-03-pod-of-three {level=2 kind=computation}
A selfed hybrid bears a pod of three seeds. A seed is wrinkled with chance $1/4$.

1. Using the binomial distribution, find the chance of 0, 1, 2 and 3 wrinkled seeds.
2. Check that your four chances add to 1.
3. What is the mean number of wrinkled seeds in a pod of three, and which value of the count is the most likely?
:::

::: exercise exr:g1-03-chisq-31 {level=2 kind=computation}
A three-to-one cross gives 120 offspring: 80 of the dominant form and 40 of the recessive form.

1. Work out the expected numbers.
2. Compute the chi-square number.
3. With the critical value for one degree of freedom, give the verdict and say what it means.
:::

::: exercise exr:g1-03-chisq-934 {level=2 kind=data}
A teaching count, offered as a worked illustration and not from a real cross, gives 160 offspring sorted into four classes expected in the ratio 9 : 3 : 3 : 1: 95, 28, 27 and 10.

1. Work out the four expected numbers.
2. Compute the chi-square number.
3. Give the degrees of freedom, the critical value and the verdict.
:::

::: exercise exr:g1-03-read-figure {level=2 kind=data}
Look again at @fig:g1-03-chisq-worked, the observed and expected counts for Mendel's four-class cross.

1. In which class is the gap between observed and expected the largest, as a share of the expected number?
2. The chi-square number is 0.47 on three degrees of freedom. Without any new arithmetic, say whether the count fits 9 : 3 : 3 : 1, and how you can tell from the bars.
3. Why does a large observed bar beside a large expected bar add little to the chi-square, even when the gap in seeds is a few?
:::

::: exercise exr:g1-03-two-genes-prob {level=2 kind=computation}
Two genes sort independently. At each gene a selfed hybrid gives the dominant form with chance $3/4$ and the recessive with chance $1/4$.

1. What is the chance an offspring shows the recessive form of both genes?
2. What is the chance it shows the dominant form of both?
3. What is the chance it shows the dominant form of the first gene and the recessive form of the second? Relate your three answers to the parts of the 9 : 3 : 3 : 1 ratio.
:::

::: exercise exr:g1-03-big-count-sensitive {level=2 kind=estimation}
A true ratio is 3 : 1, but a grower's cross is in truth slightly off it, say 3.1 : 1. At 3 : 1 the recessive form has fraction 0.25; at 3.1 : 1 it has fraction $1/4.1 = 0.244$.

1. In a count of 40, estimate the expected recessive count under each ratio, and compare their difference with the ordinary scatter of a count, about $\sqrt{np(1-p)}$. Would the chi-square test be likely to notice the departure?
2. Estimate, to an order of magnitude, how large a count the grower would need before the test would usually notice the 3.1 : 1 departure.
3. What does this tell you about reading a rejected ratio from a large count, and why "statistically rejected" and "importantly different" are not the same?
:::

::: exercise exr:g1-03-design-test {level=2 kind=context}
You are given a bag of seeds from a cross that someone claims follows a 3 : 1 ratio, and a hand lens.

1. Describe how you would test the claim: what you would count, how many, and what you would compute.
2. State the null hypothesis, the degrees of freedom and the critical value you would use.
3. Say what result would make you reject the claim, and what result would let it stand. Why can neither result prove the claim true?
:::

::: exercise exr:g1-03-binomial-build {level=3 kind=derivation}
Build the binomial chance of exactly $k$ wrinkled seeds in a family of $n$, where each seed is wrinkled with chance $p$.

1. Using the product rule, give the chance of one particular family in which a named set of $k$ seeds is wrinkled and the rest are round.
2. Explain why there are $\binom{n}{k}$ such families, and why the sum rule lets you add them.
3. Put the two together to get $P(k) = \binom{n}{k} p^{k}(1-p)^{n-k}$, and check it gives $p^{n}$ for $k = n$.
:::

::: exercise exr:g1-03-fisher-explain {level=3 kind=context}
Set out Fisher's 1936 argument about Mendel's data so that it is fair to everyone.

1. What is the statistical fact that Fisher found, and is it disputed?
2. What did Fisher suggest as its cause, and what have later workers concluded?
3. Why can the cause not be settled for certain, and why is it wrong to say Fisher proved Mendel cheated?
:::

::: exercise exr:g1-03-too-good-judge {level=3 kind=data}
A student runs the coin lab of @lab:g1-03-coins-and-chisq twenty times with fair coins and reports that the chi-square was below 0.05 in every single run, a near-perfect fit to 3 : 1 each time.

1. Is such a result what a true ratio should give over twenty runs? Use the idea that the chi-square averages near its degrees of freedom.
2. What, besides luck, might produce a run of fits this good?
3. What would you ask the student to check, and how does this echo Fisher's argument?
:::

::: exercise exr:g1-03-which-ratio {level=3 kind=derivation}
A cross of 200 offspring gives 148 of one form and 52 of the other.

1. Test the count against a 3 : 1 ratio: expected numbers, chi-square, degrees of freedom and verdict.
2. Test the same count against a 7 : 3 ratio in the same way.
3. If the count passes both tests, what does that show about the power of one count to pick a ratio, and what would you do to tell the two ratios apart?
:::
