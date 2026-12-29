---
title: "Choices and loops: wrong ideas"
---

Each of these ideas has a good reason behind it, and most people who write programs have held one of them.

::: misconception mis:f6-03-treats-all-fairly (A loop treats all seeds alike, so the result is fair)
It is true that each seed gets the same question. But the same wrong question for all is a wrong result for all. With the cases in the wrong order, no bean is ever large, whichever bean you take (@sec:one-seed-one-question).
:::

::: misconception mis:f6-03-equals (The sign = asks whether two things are equal)
That is what it means at school. In Go, `=` puts a value into a box, and `==` asks the question. The line `sum = sum + 5` is an order and not a statement (@sec:count-and-add-in-a-loop).
:::

::: misconception mis:f6-03-ran-so-right (It ran to the end, so the loop is right)
A loop that goes too far stops with a message. A loop that starts one letter late, or a box that is emptied in each round, gives no sign at all. Compare with a small case done by hand (@sec:one-step-too-many).
:::

::: misconception mis:f6-03-watches (The machine watches the condition all the time)
It asks the condition only before each round. If the condition becomes false in the middle of a round, the machine still carries out the rest of that round. That is why the bean stops at 390.6 mg and not at 390 (@sec:a-loop-that-waits).
:::
