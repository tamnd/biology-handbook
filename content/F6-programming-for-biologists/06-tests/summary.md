---
title: Summary
---

- A [[unit-test]] runs one small part of a program and compares the result with an answer that is known from elsewhere. In Go it is a function `TestXxx` in a file that ends in `_test.go`, and `go test` runs it. See each test fail once (@sec:a-known-answer-first).
- Write the test before the code. The wanted answer forces you to say what you mean, as with the cold night of the maize, which has given two answers under one name (@sec:the-test-before-the-code).
- Put cases into a table: the usual, the edges, and what the function must refuse. One case can be right for a wrong reason (@sec:a-table-of-test-cases).
- When a test fails, read the number, make the case small, look in the middle, repair one thing, and keep the small case as a test (@sec:when-a-test-fails).
- A [[property-test]] checks a rule on many inputs that the machine makes. The Hamming distance keeps three rules, and a test of all 64 codons found a loop that started one place late (@sec:a-rule-for-every-input).
- A test that passes says something about its own inputs. It is blind to a misunderstanding that it shares with the program, and to a wrong question (@sec:what-tests-cannot-show).
- Several weak checks behind each other make a strong one (@sec:tests-across-scales).

@fig:f6-06-summary puts the chapter on one picture.

::: figure fig:f6-06-summary {fig=f6-06-summary width=1 alt="A round of four stations joined by arrows, with a maize plant in the middle: a sheet with a pencil, the wanted answer by hand; a sheet with the lines of a program; a balance that compares two values; a magnifying glass over a moth, the search for a fault. From the balance an arrow also leads out to a net in a river, with one fish that swims past it."}
The chapter in one picture. Cover the words and tell the story: where the wanted answer comes from, what is compared with what, where the way leads after a failure, and which fish swims past the net.
:::

You can now say of a program of your own not only that it runs, but on which inputs you have compared it with which known answers. From here on each program of this volume has such a test beside it.

## New terms

| New term | Section |
| --- | --- |
| unit test | @sec:a-known-answer-first |
| debugging | @sec:when-a-test-fails |
| Hamming distance | @sec:a-rule-for-every-input |
| property test | @sec:a-rule-for-every-input |

## Recall

Close the book and answer on paper. These questions go back to earlier chapters and to F4.

::: check chk:f6-06-recall
1. What does the compiler find, and what does it not find? (Chapter 1, Hello, cell.)
2. Why does 0.1 + 0.2 not print 0.3, and how do you compare such numbers? (Chapter 2, Names and numbers.)
3. A loop should visit all letters of a text of 12 letters. Which numbers does `i` take? (Chapter 3, Choices and loops.)
4. Why does `mean` give an error for an empty slice, and not 0? (Chapter 5, Many things.)
5. Why do you repeat a measurement on several plants, and not several times on the same leaf? (Volume F4.)
:::
