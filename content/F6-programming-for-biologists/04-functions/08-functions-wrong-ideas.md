---
title: Functions, wrong ideas
---

Read each idea, stop, and say what is wrong with it before you read on.

::: misconception mis:f6-04-it-changes-my-number (The function has changed my number)
It looks so, because the function wrote a new number into a box with the same name. But this box belongs to the function. A number goes in as a copy, and your own box changes only when you write into it, as in `cells = divide(cells)` (@sec:what-a-function-may-change).
:::

::: misconception mis:f6-04-zero-means-nothing (When there is no answer, give back 0)
Zero is an answer. A share of 0 says that a sequence has no G and no C, and that can be true. If the same 0 also means "the text was empty", nobody can tell the two apart later. Give back an error with the reason (@sec:when-a-function-cannot-answer).
:::

::: misconception mis:f6-04-only-for-repeats (A function is worth it only when I need it twice)
Not having to copy is one reason. There is another: a name. `cellsPerMl(52, 1)` tells the reader what happens, and `52 / 0.0001` does not. A part with a name can also be checked by itself with a value that you know (@sec:functions-made-of-functions).
:::
