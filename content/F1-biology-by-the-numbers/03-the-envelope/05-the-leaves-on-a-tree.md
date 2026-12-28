---
title: The leaves on a tree
---

Now put the three moves together on the running example, and watch an answer with an honest width come out the far end. The split is the four factors of @sec:split-into-factors. The brackets are the lows and highs of @sec:a-low-and-a-high. The working number for each factor is the geometric mean of @sec:the-geometric-mean. Multiply the four working numbers for the best estimate, and multiply the four lows and the four highs for the range. @fig:f1-03-leaves-strip walks the estimate from one twig up to the whole crown.

::: figure fig:f1-03-leaves-strip {fig=f1-03-leaves-strip width=1 alt="Six panels in two rows, each row read from left to right, building the estimate of the leaves on a tree. Panel one: a single twig carrying about 40 leaves. Panel two: a small branch carrying about 20 twigs. Panel three: a limb carrying about 20 branches. Panel four: the whole tree carrying about 6 limbs. Panel five: the four numbers multiplied, 40 times 20 times 20 times 6. Panel six: the answer, about 100000 leaves, with a range from about 6000 to about 1500000."}
The estimate, one layer at a time. Each of the first four panels is a factor guessed as a geometric mean: about 40 leaves on a twig, 20 twigs on a branch, 20 branches on a limb, 6 limbs on the tree. The fifth panel multiplies them; the sixth states the answer, about $10^5$ leaves, with the honest range that the low and high guesses give.
:::

::: estimate est:f1-03-leaves (The leaves on a large tree)
Take the geometric mean of each factor's low and high, from @sec:a-low-and-a-high:
$$ N_1 = \sqrt{20 \times 80} = 40, \qquad N_2 = \sqrt{10 \times 40} = 20, $$
$$ N_3 = \sqrt{10 \times 40} = 20, \qquad N_4 = \sqrt{3 \times 12} = 6. $$
These are the leaves on a twig, the twigs on a branch, the branches on a limb, and the limbs on the tree. Their product is the best estimate of the leaves on the tree:
$$ N = 40 \times 20 \times 20 \times 6 = 9.6 \times 10^{4}, $$
about one hundred thousand leaves, $1 \times 10^{5}$. For the range, multiply the four lows for the smallest believable tree, and the four highs for the largest:
$$ N_\mathrm{low} = 20 \times 10 \times 10 \times 3 = 6 \times 10^{3}, \qquad N_\mathrm{high} = 80 \times 40 \times 40 \times 12 = 1.5 \times 10^{6}. $$
So the honest answer is about $10^{5}$ leaves, somewhere between $6 \times 10^{3}$ and $1.5 \times 10^{6}$, that is, roughly $10^{4}$ to $10^{6}$.
:::

Three things in that result are worth dwelling on. First, the best estimate, $9.6 \times 10^{4}$, is the geometric mean of the low product and the high product: $\sqrt{(6 \times 10^{3}) \times (1.5 \times 10^{6})} = 9.6 \times 10^{4}$. The per-factor geometric means multiply to the geometric mean of the whole, because on the ladder of sizes the positions simply add, as @rem:f1-03-log-midpoint showed. Second, the range is wide, a factor of about ten each way, because four brackets of a factor of three or four each compound into one broad bracket. That width is honest: it is what guessing four factors buys you, and pretending to a narrower answer would be false precision. Third, despite the width the estimate is useful. It says the leaves number about a hundred thousand, surely more than a thousand and surely fewer than ten million. @fig:f1-03-estimate-range draws that band.

::: figure fig:f1-03-estimate-range {fig=f1-03-estimate-range width=0.85 alt="A logarithmic scale of the number of leaves, marked at powers of ten from ten cubed to ten to the seventh. A shaded band runs from the low, about 6000, to the high, about 1500000. A point in the middle of the band marks the best estimate, about 100000. The band spans roughly two rungs of the ladder either side of the point."}
The answer as a band. The best estimate, about $10^{5}$ leaves, sits in the middle. The band reaches from the product of the lows to the product of the highs, about $6 \times 10^{3}$ to $1.5 \times 10^{6}$. The width is the honest cost of four guessed factors, and the band still pins the count to about a hundred thousand.
:::

This answers the first Predict question. A large tree carries on the order of a hundred thousand leaves, not a thousand and not ten million. Counts in the literature for big broadleaf trees run from tens of thousands to a few hundred thousand, inside the band, so the armchair estimate holds up. Now make an estimate of your own, on something you can afterwards check by counting, so you learn how close the method comes.

::: lab lab:f1-03-grains-in-a-jar (The grains in a jar) {kind=home kit=kitchen hazard=0 minutes=40 replicates=3 control="count a second, separately measured scoop and check that the two per-scoop counts agree" people=none}
*Question.* How many grains of rice are in a jar, and how close does an estimate come to a count?

*Your prediction.* Before you measure anything, guess the number of grains in the full jar as a low and a high, then take their geometric mean as your single estimate. Write all three down. This is a pure armchair guess, and you will score it later.

::: safety
This lab has no hazard. Do not eat rice straight from the floor if you spill it, and put the food back in its jar when you finish.
:::

*You need.* A jar or clear tub filled with rice, dried beans or lentils, a tablespoon, a small cup, and paper to write on.

*Steps.*

1. Split the count into two factors: grains in one level tablespoon, and tablespoons in the jar. These are the factors you will estimate and then check.
2. Estimate each factor as a low and a high, and take the geometric mean of each. Multiply the two geometric means for an estimate of the whole jar. Write it down beside your first armchair guess.
3. Now measure. Count the grains in one level tablespoon by hand. Do this three times, with three separate spoonfuls, and take the lowest and highest counts as your low and high for grains per spoon.
4. Find the tablespoons in the jar by spooning the jar out level by level and counting the spoonfuls, or by measuring the jar's volume and the spoon's volume and dividing.
5. Multiply the measured grains per spoon by the measured spoonfuls for a counted total, carrying a low and a high through from step 3.

*Analysis.* You now have two numbers: an estimate, made before counting, and a count. Score the estimate by the ratio of the two, estimate divided by count. A ratio between about one third and three means the estimate landed within a factor of three, which is a good Fermi estimate. Say whether your estimate's range overlaps the count's range; if it does, the two agree. If the ratio is far from one, find the factor you guessed worst and say by how much.

*What could be wrong.* Grains settle and pack, so a scooped spoon from the top may hold fewer than one from deep in the jar; stir before each scoop. A heaped spoon holds far more than a level one, so level every spoon with a knife. The control, a second measured scoop, tells you how much your per-spoon count wanders. The largest error is usually the number of spoonfuls in the jar, not the grains per spoon, so measure that step with care.

*Next.* Repeat with a different grain, beans in place of rice, and predict first how the count will change. Larger grains mean fewer per spoon but the same spoonfuls per jar, so the count should fall in proportion to the grain's volume. Check whether it does.
:::

The lab teaches the one thing an estimate cannot teach on its own: how close it came. Over many such scorings you build a feel for which guesses are safe and which are shaky, and your brackets tighten honestly. The next section gives the other check, the one you can use when no count is possible: a second, independent estimate of the same quantity.

::: check chk:f1-03-carry-range
In the leaves estimate, which single factor's bracket is widest by ratio, and how would halving that factor's width, by looking at a real limb, change the width of the final answer?
:::

::: check chk:f1-03-score-ratio
Your jar estimate is $4 \times 10^{4}$ grains and your count is $7 \times 10^{4}$. Work out the score ratio, and say whether this counts as a good Fermi estimate and why.
:::
