---
title: Add chances, not scores
---

You have one sign for each letter. But a read of 154 letters came from one phage in the drop, and you must say yes or no to the whole read. So you need one number for it: how many wrong letters should you expect in this read? If the answer is 0.1, the read is most likely clean. If it is 5, it is not.

How do you get it from 154 scores? Most people take the average first. Try it on a small case.

## By hand

Here are two reads of ten letters, an example with made-up scores.

- Read A has the score 20 under each letter.
- Read B has the score 22 under nine letters and the score 2 under one.

The average of read A is 20. The average of read B is $(9 \times 22 + 2)/10 = 200/10 = 20$. Equal. But look at the poor letter of read B. A score of 2 means a chance of $10^{-0.2} = 0.63$. More often than not, this letter is wrong.

Now count wrong letters. In read A each letter is wrong with the chance 0.01, so ten letters bring $10 \times 0.01 = 0.10$ wrong letters. In read B the nine good letters bring $9 \times 0.0063 = 0.057$, and the poor one brings 0.63. Together that is 0.69, almost seven times as much. @fig:f6-09-same-average shows both.

::: figure fig:f6-09-same-average {fig=f6-09-same-average width=1 alt="Two reads of ten letters. Read A has the score 20 and a tiny red square on each letter. Read B has 22 on nine letters and 2 on the seventh, which has a large red square. Both have the mean score 20. The cup of read A holds 0.10 wrong letters, the cup of read B 0.69."}
The same average score, and seven times the doubt. The area of a red square is the chance that the letter is wrong. The cup collects all the squares of a read.
:::

Why may we add the chances? Think of beans. A bag with one red bean in a hundred gives 0.01 red beans for each draw, on average. A draw from a bag with 63 red beans in a hundred adds 0.63. You add what each draw brings, and it does not matter that the bags differ. This sum is the [[expected-number>]] of red beans. It is also right when a wrong letter is often followed by a second one.

So the rule is: turn each score into a chance, then add the chances. In a formula, the expected number of wrong letters in a read with $L$ letters is $p_1 + p_2 + \dots + p_L$ [@edgar2015].

Why does the average of the scores fail? A score is a logarithm. If you add logarithms, you multiply the chances behind them. The poor letter, which brings most of the wrong letters, is then diluted by its good neighbours.

## The wrong program first

Here is the function that most people write. It compiles, and it runs.

```go file=examples/F6/c09average/main.go region=average
// wrongLetters works with the average score. This is WRONG.
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, sign := range scores {
        sum += float64(sign) - 33
    }
    average := sum / float64(len(scores))
    return float64(len(scores)) * math.Pow(10, -average/10)
}
```

```text file=examples/F6/c09average/session.txt region=run
$ go run . lambda-reads.fastq
III+       0.0022
read 171   0.1483
all reads  78.3
```

You can work out the first line by hand. `III+` has the scores 40, 40, 40 and 10. The chances are 0.0001 three times and 0.1 once, so the sum must be 0.1003. The program says 0.0022. It is 45 times too small, and no message came.

## The right program

The repair moves one step into the loop. Each score becomes a chance before anything is added.

```go file=examples/F6/c09sum/main.go region=sum
// wrongLetters adds the chances of a wrong letter, one chance for
// each sign of the score line.
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, sign := range scores {
        score := float64(sign) - 33
        sum += math.Pow(10, -score/10)
    }
    return sum
}
```

| Round | `sign` | `score` | chance | `sum` after the round |
| --- | --- | --- | --- | --- |
| 1 | `I` | 40 | 0.0001 | 0.0001 |
| 2 | `I` | 40 | 0.0001 | 0.0002 |
| 3 | `I` | 40 | 0.0001 | 0.0003 |
| 4 | `+` | 10 | 0.1 | 0.1003 |

```text file=examples/F6/c09sum/session.txt region=run
$ go run . lambda-reads.fastq
III+       0.1003
read 171   1.7741
all reads  530.8
```

The first line agrees with the sum by hand. Now look at read 171. Its average score is 30.2, which sounds fine, and the wrong program promised 0.15 wrong letters. The right one says 1.77.

And in all 1,000 reads of the virus? The right sum is 530.8 wrong letters among 154,000, and the wrong one is 78.3. The right one means 3.4 wrong letters in 1,000. Can this be true? Others read known DNA and counted 2.4 in 1,000 in one study [@pfeiffer2018], and about 6 and 11 in 1,000 for the two ends in another [@schirmer2015]. The size is right.

**One line to change.** Replace the text `"III+"` by `"++++"` in both programs. Which of them is now right, and why?

::: pitfall pit:f6-09-average-first (An average hides the one bad letter)
Never average Phred scores and turn the result into a chance. Turn first, add afterwards. The same holds for other scales that are made with logarithms, such as the pH.
:::

::: check chk:f6-09-two-reads
Read C has the scores 30, 30, 30 and 10. Read D has 25, 25, 25 and 25. Which one has the higher average, and which one the fewer wrong letters to expect?
:::
