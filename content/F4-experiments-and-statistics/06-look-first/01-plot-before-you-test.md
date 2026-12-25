---
title: Plot before you test
---

A test is a machine that turns data into a decision. It takes your measurements in at one end and gives a yes or a no at the other: the groups differ, or they do not. Like any machine, it works on what you feed it, and it cannot warn you when the data are not the kind it was built for. That warning has to come from you, and it comes from one thing: you look at the data first. You draw them, and you read the drawing, before you run any test at all.

A plot of the data shows you three things that no single number can hold. It shows the middle, where the bulk of the values sit. It shows the spread, how far the values reach on either side of the middle. And it shows any odd value, a point that sits far from the rest. A mean gives you the middle and nothing else. A mean with an error bar gives you the middle and a hint of the spread, and still nothing about an odd value or the shape. Only the plot gives you all of it at once.

The shape is the part people forget, because no summary number names it. Shape is whether the values make one hump or two, whether they are even or lopsided, whether they bunch at one end with a long tail at the other. @fig:f4-06-opening-plate is the plainest case: eight numbers whose mean is ten, drawn first as a bar and then as every point. The bar is one tidy block. The points are two clumps with a hole in the middle, and the mean of ten falls in the hole, on a value that not one seedling had. The bar is true and useless. It reports a middle that describes none of the data.

::: check chk:f4-06-why-look
A friend has measured the mass of twenty fish and is about to run a test to compare them with another tank. Name two things a plot of the twenty masses could show the friend that the mean mass on its own would hide.
:::

Looking first is cheap, and the cost of skipping it is dear. A test that assumes the data make one group will give a clean, wrong answer when the data make two. A test built on the mean will chase an odd value that a plot would have flagged in a second. Once the test has spoken, its answer looks firm, and the trouble underneath it is hard to see. The plot catches the trouble while it is still easy to catch, before a number has hidden it.

::: example ex:f4-06-two-means-agree (Two means that agree and two groups that do not)
A laboratory treats one dish of cells with a drug and leaves another as a control, then measures how fast the cells divide. Both dishes come out with a mean division time of twenty hours, so a quick glance says the drug did nothing. A plot of every cell tells another story. In the control dish the times cluster tight around twenty. In the treated dish half the cells divide in twelve hours and half in twenty-eight, and the two halves average to twenty. The drug split the cells into a fast group and a slow group, which is a large effect, and the equal means hid it. Nobody would have known from the two numbers.
:::

This habit sits before every method in the rest of the volume. You draw the data, you look, and only then do you reach for a test. The next three sections give you the tools to draw and read a plot well: every point for a small sample, the middle and the spread in numbers, and the box plot for a sample too large to draw point by point.
