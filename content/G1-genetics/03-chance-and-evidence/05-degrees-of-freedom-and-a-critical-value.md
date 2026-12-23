---
title: Degrees of freedom and a critical value
---

A chi-square number is a measure of misfit, but 0.26 and 5.33 mean nothing until you know what chance would produce. If the ratio is true and only chance moves the count, the chi-square number is itself a random thing: repeat the cross and you get a different count, and a different chi-square. Statisticians have worked out how that random chi-square is spread, and the spread depends on one whole number, the degrees of freedom. Fix that number and you can say how large a chi-square chance will give, and how often.

The degrees of freedom count the class counts that are free to vary once the total is fixed. Suppose a cross has $c$ classes and you have counted $N$ offspring in all. The class counts are not all free: they must add to $N$. So once you know the counts in the first $c - 1$ classes, the last is settled. One count is tied down, and $c - 1$ are free.

::: definition def:degrees-of-freedom (Degrees of freedom)
The **degrees of freedom** of a goodness-of-fit test are the number of class counts free to vary once the total is fixed. For a test of a count against a fully stated ratio with $c$ classes,
$$ \text{degrees of freedom} = c - 1. $$
A two-class cross such as three to one has one degree of freedom; a four-class cross such as 9 : 3 : 3 : 1 has three.
:::

With the degrees of freedom in hand, the spread of the chi-square number under the null hypothesis is a known curve, one curve for each degree of freedom. @fig:g1-03-chisq-curves draws the curves for one and three degrees of freedom. Both lean to the left, so a small chi-square is common and a large one is rare, which is why a close fit is the usual result of a true ratio. The more classes, and so the more degrees of freedom, the further right the curve sits. More classes give more places for a gap to appear, and so a larger chi-square even when the ratio holds.

::: figure fig:g1-03-chisq-curves {fig=g1-03-chisq-curves width=0.95 alt="Two chi-square curves on one pair of axes. The horizontal axis is the chi-square value from 0 to 12, the vertical axis is the chance density. The first curve, for one degree of freedom, is a solid line that is very high near zero and falls steeply, hugging the axis beyond about 4. The second curve, for three degrees of freedom, is a dashed line that rises from zero to a low hump near 1 and then falls slowly, still above the axis at 8. A vertical line at 3.84 cuts the one-degree curve, and the small area to its right is shaded: this is the upper 5 percent. A second vertical line at 7.81 cuts the three-degree curve, and the small area to its right is shaded likewise. Labels read 1 degree of freedom, 3 degrees of freedom, and 5 percent critical values 3.84 and 7.81."}
The spread of the chi-square number when the ratio is true, for one and three degrees of freedom. Each vertical line is the critical value that only 5 percent of counts pass. A chi-square to the left of its line is an ordinary result; one to the right is in the rare 5 percent.
:::

Now the verdict. Choose a line on the curve beyond which a chi-square is counted as too large to blame on chance. The usual line cuts off the largest 5 percent of the curve: the chi-square value that a true ratio exceeds only once in twenty counts. That value is the critical value, and it depends only on the degrees of freedom. If your chi-square is below the critical value, the count is an ordinary one for a true ratio, and you do not reject the null hypothesis. If it is above, the count is in the rare 5 percent, and you reject the ratio. The 5 percent line is a convention, not a law of nature; the deeper idea of the tail probability behind it, the p-value, belongs to statistics (Volume F4).

| Degrees of freedom | Critical value at 5 percent |
| --- | --- |
| 1 | 3.84 |
| 2 | 5.99 |
| 3 | 7.81 |
| 4 | 9.49 |

Apply the table to the counts already worked. Mendel's round and wrinkled seeds gave a chi-square of 0.26 with one degree of freedom (@sec:when-does-a-count-fit). The critical value at one degree of freedom is 3.84, and $0.26$ is far below it, so the count is an ordinary result for a true three-to-one ratio: you do not reject it. The grower's 85 and 15 gave a chi-square of 5.33, also with one degree of freedom. That is above 3.84, in the rare 5 percent, so you reject three to one for that count. This is the answer to your first prediction: the gap of ten in a hundred is too large to blame on chance, and the three-to-one theory does not fit the grower's count.

The four-class cross puts every step together, degrees of freedom and all.

::: example ex:g1-03-chisq-dihybrid (A full chi-square test of a nine to three to three to one cross)
Mendel's two-gene cross gave 556 seeds: 315 round yellow, 108 round green, 101 wrinkled yellow and 32 wrinkled green [@mendel1866]. Does the count fit 9 : 3 : 3 : 1?

*Null hypothesis.* The seeds follow 9 : 3 : 3 : 1, and every gap is chance.

*Expected numbers* (@sec:expected-numbers): 312.75, 104.25, 104.25 and 34.75.

*Chi-square number.* Pair each count with the expected number of its class, square the gap, divide by the expected number, and add:
$$ \frac{(315 - 312.75)^{2}}{312.75} + \frac{(108 - 104.25)^{2}}{104.25} + \frac{(101 - 104.25)^{2}}{104.25} + \frac{(32 - 34.75)^{2}}{34.75} = 0.016 + 0.135 + 0.101 + 0.218 = 0.47. $$

*Degrees of freedom.* Four classes, so $4 - 1 = 3$.

*Verdict.* The critical value at three degrees of freedom is 7.81, and $0.47$ is far below it. The count is an ordinary result for a true 9 : 3 : 3 : 1 ratio, so you do not reject it. The fit is good. @fig:g1-03-chisq-worked shows the four counts beside their expected numbers.
:::

::: figure fig:g1-03-chisq-worked {fig=g1-03-chisq-worked width=0.95 alt="A grouped bar chart with four class labels along the bottom: round yellow, round green, wrinkled yellow, wrinkled green. For each class two bars stand side by side, the observed count and the expected number. Round yellow: 315 observed against 312.75 expected, nearly equal and much the tallest pair. Round green: 108 against 104.25. Wrinkled yellow: 101 against 104.25. Wrinkled green: 32 against 34.75, the shortest pair. In every class the two bars are almost the same height, with the observed bar in the accent colour and the expected bar in grey. A note reads observed and expected are close in every class, chi-square 0.47 on 3 degrees of freedom."}
Mendel's four-class count beside the numbers that 9 : 3 : 3 : 1 predicts. In each class the observed bar and the expected bar are nearly level, which is why the chi-square number is small. The eye and the test agree: the count fits the ratio.
:::

A word on the limits of the test. The chi-square test is for counts of whole things in separate classes, not for measured quantities such as weights or lengths. It needs the expected number in each class to be reasonably large, about five or more, or the curve is a poor guide. A cross with a tiny class needs a larger total or a different test. And a count that passes the test has not proved the ratio. It has only failed to give a reason to reject it, which is a weaker and more honest claim. The next section shows what happens when a fit is not merely good, but too good.

Before that, run the whole test with your own hands. You do not need a plant: two coins make a three-to-one cross, because two tails together have chance one quarter, exactly the chance of a recessive seed.

::: lab lab:g1-03-coins-and-chisq (Test a ratio with coins, and see chi-square find a bias) {kind=home kit=kitchen hazard=1 minutes=45 days=1 replicates=3 people=none control="a run with fair coins, whose count should pass the test, set against a run with a weighted coin, whose count should fail"}
*Question.* Does a run of coin tosses fit the three-to-one ratio it should follow, and does the chi-square test notice when you load a coin so the ratio is wrong?

*Your prediction.* Before you start, write down how close to 25 "both tails" in 100 tosses you expect. Then write whether you think a lightly weighted coin will give a chi-square above or below the critical value of 3.84.

::: safety
Coins and modelling clay are small and must be kept away from small children, who may put them in the mouth. Pick up any coin that falls. Wash your hands when you finish.
:::

*You need.* Kit 0, the kitchen: two coins of the same kind, a small piece of modelling clay or sticky tack, a pen and paper. A third coin is useful for the second run.

*Steps.*

1. Toss the two coins together 100 times. Each toss stands for one seed: two tails together is the recessive form, anything else is the dominant form. Record the two counts. They should come near 25 and 75.
2. Work out the expected numbers for three to one in 100 tosses, which are 25 and 75, and compute the chi-square number by the formula of @sec:when-does-a-count-fit. There is one degree of freedom.
3. Compare your chi-square with the critical value 3.84 from the table. Most fair runs fall below it and pass.
4. For the control, now load one coin: press a thin layer of clay onto one face so that face lands up a little more often. Repeat the 100 tosses and the chi-square with the loaded coin in place of a fair one.
5. Repeat the whole thing three times, so you see how the chi-square itself jumps about from run to run even with fair coins.

*From tosses to a test.* The fair runs show the ordinary scatter of a true ratio: the chi-square changes from run to run, and usually, but not always, stays below 3.84. About one fair run in twenty will pass the critical value by chance, which is the 5 percent convention made real. The loaded runs show the test working. A steady bias pushes "both tails" away from 25, the gap grows, and the chi-square climbs above 3.84 more and more often as you load the coin harder.

*What could be wrong.* A coin spun or slid rather than tossed may favour a face without any clay, so toss the same way each time. Too little clay changes nothing you can see in 100 tosses, because the binomial spread hides a small bias. A larger total, say 400 tosses, finds a smaller bias. This is the lesson that a bigger count tests a ratio with more force.

*Cleaning.* Peel the clay off the coin and put everything away. Wash your hands.

*Next.* Use three coins at once for a different ratio, or toss four coins and test the 9 : 3 : 3 : 1 pattern by reading two pairs as two genes. Count how often, over twenty fair runs, the chi-square passes 3.84, and compare with the one-in-twenty the 5 percent line predicts.
:::

::: check chk:g1-03-why-c-minus-one
A cross has four classes. Why are there three degrees of freedom and not four? Explain what it means for one class count to be fixed once the others are known.
:::

::: check chk:g1-03-use-the-table
A three-to-one cross gives a chi-square of 2.1. How many degrees of freedom does it have, what is the critical value, and do you reject the ratio or not?
:::

::: check chk:g1-03-pass-not-prove
A count passes the chi-square test for a 9 : 3 : 3 : 1 ratio. Why is it wrong to say the test has proved the ratio true? What has the test shown?
:::
