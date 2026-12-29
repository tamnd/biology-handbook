---
title: Summary
---

- Of 10,388 published notebooks whose packages could all be installed, 879 gave the same result again. The stranger who runs your program may be you in five years (@sec:could-a-stranger-run-it).
- Version control stores each version of a folder as a commit, with a date, an author and a sentence that says why. A side branch holds an idea until you know whether it is good (@sec:a-tree-of-versions).
- A repair is a new commit. A test that fails comes first, then `git revert`, and the mistake stays in the story. Leaving out the 180 rows without a number changed 1,263 records to 1,083, without an error (@sec:a-mistake-and-its-repair).
- `go.mod` and `go.sum` fix the versions, a hash seals the table, a note says what ran, and continuous integration runs the tests on a fresh computer (@sec:fix-the-versions).
- No licence means that nobody else may copy or change a work. CC BY asks for credit, a link to the licence and a word about your changes. Of 1,344 records of tree sparrows, 1,263 came under it (@sec:a-licence-for-code-and-data).
- Code from a machine gets the treatment of any other code: a known answer first, each line read, the licence kept, and a sentence that says so (@sec:a-machine-that-writes-code).
- The project is done when a clone gives the same picture and `git status` prints nothing (@sec:your-own-project-from-end-to-end).

@fig:f6-16-summary puts the chapter on one picture.

::: figure fig:f6-16-summary {fig=f6-16-summary width=1 alt="A sparrow and a computer with a picture of bars stand on the left. A parcel in the middle holds a sheet of code, a table, a row of versions, a lock and a licence. On the right another computer shows the same bars, with a tick."}
The chapter in one picture. Tell the story with the words covered: what goes into the parcel, and how do you know that it arrived whole?
:::

You can now write a program that answers a question about living things, and hand it to a stranger with everything that they need to check you.

## New terms

| New term | Section |
| --- | --- |
| version control | @sec:a-tree-of-versions |
| commit | @sec:a-tree-of-versions |
| dependency of a program | @sec:fix-the-versions |
| continuous integration | @sec:fix-the-versions |

## Recall

Close the book and answer on paper. These questions go back over the whole volume and to Volume F4.

::: check chk:f6-16-recall
1. What does the compiler do with the text that you write? (Chapter 1.)
2. Why does a good name such as `massGrams` hold a unit? (Chapter 2.)
3. A loop goes along 1,263 rows with `range`. How many times does its body run? (Chapter 3.)
4. What should a function do when it cannot answer? (Chapter 4.)
5. Which tool counts things by name: a slice or a map? (Chapter 5.)
6. What can a test never show? (Chapter 6.)
7. Why do you write down the seed of a random program? (Chapter 11.)
8. You measure 50 pairs of characters and report the one with p = 0.03. What is wrong? (Volume F4, Chapter 16.)
:::
