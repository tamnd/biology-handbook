---
title: Wrong ideas to watch for
---

Each idea below is common, and each has a grain of sense in it. Say first what is wrong, and then read on.

::: misconception mis:g1-03-exact-ratio (A three-to-one cross must give exactly three to one)
A ratio is a statement about chances, so it is tempting to expect the count to land on it: 75 and 25 out of a hundred, every time. But chance moves each count. A real count scatters around the expected numbers, and the binomial spread says by how much. A count of 72 and 28, or 78 and 22, fits three to one perfectly well. Expecting the exact ratio turns the ordinary jitter of chance into a false alarm. @sec:counting-a-family shows the spread, and @sec:when-does-a-count-fit shows how to judge a gap.
:::

::: misconception mis:g1-03-big-chisq-proves (A large chi-square can prove the ratio is wrong)
A large chi-square does count against a ratio, so it is easy to read it as proof. But a test can never prove a claim. A chi-square above the critical value means the count would be unusual if the ratio were true, unusual enough, by the 5 percent convention, to reject the ratio. Even a true ratio gives such a count about once in twenty times. Rejecting a ratio is a decision that may be wrong, not a proof that it is false. @sec:degrees-of-freedom-and-a-critical-value sets out what the critical value does and does not mean.
:::

::: misconception mis:g1-03-chisq-is-probability (The chi-square number is the chance the ratio is true)
The test gives a number, and the number feels like it should be a probability of the ratio. It is not. The chi-square number is a measure of misfit, and the critical value tells you how often chance would give a misfit that large *if the ratio were true*. It says nothing about the chance that the ratio is true, which the test cannot reach. A test can reject a null hypothesis or fail to reject it; it can never give the odds that the hypothesis holds. @sec:when-does-a-count-fit draws this one-sided logic out.
:::

::: misconception mis:g1-03-pass-proves (Passing the test can prove the ratio)
When a count passes the chi-square test, the ratio stands, so surely the test has confirmed it. It has not. Many ratios can pass on the same count, especially a small one. Failing to reject a ratio means only that the count gives no reason to doubt it, which is weaker than proof. A different ratio, close to the first, might fit the same count equally well. @sec:degrees-of-freedom-and-a-critical-value states the honest claim: not proved, only not rejected.
:::

::: misconception mis:g1-03-more-data-always (More data always make the test better)
A large count is a better test than a small one, so more data seem always to help. Mostly they do, but not without care. The chi-square curve is a good guide only when the expected number in each class is reasonably large, about five or more; a huge total split into one tiny class can still mislead. And a large count will reject a ratio that is only slightly off, a difference too small to matter, because the test grows ever more sensitive as the count grows. More data sharpen the test; they do not free you from reading what it says. @sec:degrees-of-freedom-and-a-critical-value gives the rule on small classes.
:::

::: misconception mis:g1-03-fisher-fraud (Fisher proved that Mendel cheated)
Fisher showed that Mendel's counts fit their ratios too closely for chance, and it is tempting to call that proof of fraud. It is not. Fisher himself pointed to an assistant and to unconscious bias, not to deliberate invention, and later workers found no evidence that Mendel set out to deceive. The statistical fact, a fit too good, is agreed; its cause is not, because the original records are lost. Mendel's ratios were right. @sec:fishers-claim tells the argument fairly, and keeps apart what is known from what is guessed.
:::
