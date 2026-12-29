---
title: Tests, wrong ideas
---

Read each idea, stop, and say what is wrong with it before you read on.

::: misconception mis:f6-06-pass-means-right (All tests pass, so the program is right)
PASS says that the program gave the wanted answers for the inputs of the tests. The function `gcShare` passed its tests and missed each small letter (@sec:what-tests-cannot-show). Say what was tested, and on which inputs.
:::

::: misconception mis:f6-06-tests-are-for-large-programs (Tests are for large programs of professionals)
Small programs give numbers that go into theses, tables and decisions. The program that turned MsbA into its mirror image was a small helper of one laboratory (@sec:tests-across-scales). A test of ten lines is the right size for a function of ten lines.
:::

::: misconception mis:f6-06-copy-the-output (The wanted answer can come from the program)
It is tempting: run the function, copy the number, paste it into the test. Such a test can tell you later that something has changed. It cannot tell you that the number was ever right (@sec:a-known-answer-first). The wanted answer must have a source of its own.
:::

::: misconception mis:f6-06-change-until-green (A failed test means: change something until it passes)
You add 1, swap two lines, or change the wanted answer. Then the message is gone, and the cause is still there. A failed test is an observation. Make the case small, look in the middle, and change one thing that you can explain (@sec:when-a-test-fails).
:::

::: misconception mis:f6-06-proof-replaces-test (What is proved need not be tested)
The proof of @prop:f6-06-differences-distance speaks about the number of differences. Your program is a text that should compute this number, and a loop that starts one place late does not (@sec:a-rule-for-every-input). In some volumes of this handbook a box says that a machine has checked a proof. That, too, is about the mathematics and not about a program.
:::
