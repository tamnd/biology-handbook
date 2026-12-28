---
title: Between and within
---

To test all the groups at once, start from a picture of what the data would look like if the treatments did nothing. The plants within a group are not identical: they differ in seed, in soil, in the corner of the bench they stood on. That within-group spread is there whether or not a treatment acts. Because of it, the mean of a group of a few plants is not a fixed number; it wobbles from the true group value by an amount set by the within-group spread. So even four groups that all got the same feed would show four means a little apart. The question of the chapter is whether the means are further apart than that wobble can explain.

That turns the one question into a comparison of two spreads. The first is the spread within the groups: how far the plants of one group scatter around their own group mean. The second is the spread between the groups: how far the group means scatter around the grand mean, the mean of all the plants pooled. The method that measures both and sets one against the other is the subject of the rest of the chapter.

::: definition def:f4-13-anova (Analysis of variance)
The test that measures these two spreads and weighs one against the other is **analysis of variance**. It asks whether three or more group means differ by more than within-group variation can explain. It splits the total spread of the pooled data into a between-group part, the scatter of the group means around the grand mean, and a within-group part, the scatter of the measurements around their own group means, then compares the two. The short name is ANOVA.
:::

Each part is measured as a variance, in the way of Chapter 7: a sum of squared deviations divided by its degrees of freedom. For the within-group part, you take each measurement's deviation from its own group mean, square it, and add the squares across every group. For the between-group part, you take each group mean's deviation from the grand mean, square it, weight it by the size of the group, and add across the groups. Dividing each sum of squares by its own degrees of freedom gives two variance estimates, called mean squares. The degrees of freedom are counted in @sec:degrees-of-freedom; here the point is the split itself.

Here is the running example of the chapter. Four groups of five seedlings each: a control and three feeds, A, B and C. The shoot height in centimetres after two weeks is below, already in order within each group.

::: example ex:f4-13-the-data (The four groups and their means)
Control: 11, 12, 13, 14, 15, with mean $\bar{x} = 13$. Feed A: 15, 16, 17, 18, 19, with mean $17$. Feed B: 13, 14, 15, 16, 17, with mean $15$. Feed C: 19, 20, 21, 22, 23, with mean $21$. Pooling all twenty plants gives a grand mean of $(13 + 17 + 15 + 21) / 4 = 16.5$ centimetres, since the groups are of equal size. The four group means run from 13 to 21, a spread of 8 centimetres. Within each group the five plants run across 4 centimetres. The between-group spread looks wide next to the within-group spread, which is the visual hint that the feeds did something.
:::

@fig:f4-13-between-within sets the two spreads side by side. On the left the treatments do nothing: the four group means sit close, within the width of the within-group scatter, and the between-group spread is no larger than the within-group spread. On the right the treatments act: the group means are pulled apart, so the between-group spread stands well above the within-group spread, which has not changed. The eye reads the difference at once. The next section turns that reading into a single number.

::: figure fig:f4-13-between-within {fig=f4-13-between-within width=1 alt="Two panels, each with four columns of points up one scale of height in centimetres and a line at each group mean. The left panel, headed no effect, has the four group means sitting close together near fifteen, no further apart than the spread of points inside one group. The right panel, headed an effect, has the same tight within-group spread but the four group means pulled far apart, climbing from twelve to twenty-one. The within-group spread is about the same in both panels; only the between-group spread has grown."}
Two made-up experiments with four groups of five plants each. In panel (a) the group means all sit near 15 centimetres. In panel (b) they climb from 12 to 21 centimetres. The scatter inside a group is about the same in both panels, so the wide gaps between the means in panel (b) come from the treatments.
:::

::: check chk:f4-13-which-spread
In the running example, within each group the five plants run across about 4 centimetres, while the four group means run from 13 to 21. Which spread is the between-group spread and which is the within-group spread, and which of the two is larger here?
:::

The within-group spread plays the part that the control spread played with two groups: it is the yardstick of ordinary variation, the amount the means would scatter even with no treatment effect. The between-group spread is what you are testing. When a treatment acts, it lifts the between-group spread and leaves the within-group spread unchanged, because it shifts whole groups without changing how the plants of one group differ among themselves. Holding the within-group spread fixed as the yardstick is the key to the whole test, and the ratio of the next section rests on it.
