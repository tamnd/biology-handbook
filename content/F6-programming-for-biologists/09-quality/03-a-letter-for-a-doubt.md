---
title: A letter for a doubt
---

At place 120 the read of our opening story says T, and the virus has A. Under this T stands the sign `1`, and the same sign stands under the doubtful T at place 136. What did the machine say with it?

It said a number. A doubt is a chance, such as one in forty, and a number like 0.0251189 under each of 154,000 letters would bury the DNA. The file has room for one sign. So the chance is packed into a whole number, and the whole number into a sign.

## From a chance to a score

Call the chance that a letter is wrong $p$. What we want to see at a glance is the number of zeros: one in ten, one in a hundred, one in a thousand. The logarithm to base ten counts them. It gives 1 for 10, 2 for 100 and 3 for 1,000. For chances below 1 it is negative: $\log_{10} 0.001 = -3$.

The **Phred score** of a letter is $-10$ times the base-ten logarithm of the chance that the letter is wrong. It has its name from a program of the 1990s, which gave each letter such a score [@ewing1998].

::: definition def:f6-09-phred-score (Phred score) {lean="none: a scale agreed on by people for a measured chance; the arithmetic is one logarithm"}
A letter that is wrong with the chance $p$ has the Phred score
$$ Q = -10 \log_{10} p, \qquad \text{and backwards} \qquad p = 10^{-Q/10}. $$
:::

You can keep the whole table in your head with one sentence: ten points more, one zero more. A score of 20 means 1 wrong letter in 100, and 30 means 1 in 1,000. A high score is a small doubt.

## From a score to a sign

Each sign on your keyboard has a number in the machine, its code (Chapter 2, Names and numbers). The code of `!` is 33, and it is the first one that you can see on paper. So the score 0 gets the sign `!`, the score 1 the next sign, and so on: add 33 to the score, and write the sign with this code [@cock2010].

@fig:f6-09-score-ruler puts the three together, the sign, the score and the chance.

::: figure fig:f6-09-score-ruler {fig=f6-09-score-ruler width=1 alt="A ruler with the scores 0, 10, 20, 30 and 40. Above them stand the signs exclamation mark, plus, 5, question mark and I, below them the chances 1, 1 in 10, 1 in 100, 1 in 1,000 and 1 in 10,000. Under each score a field of dots has one red dot, among 1, 10, 100, 1,000 and 10,000."}
Ten points more, one zero more. Each field has one red dot, the wrong letter, among all the letters with this score. From one field to the next there are ten times as many letters to each wrong one.
:::

Now decode the sign under the two doubtful letters by hand.

::: example ex:f6-09-sign-one (The sign under letter 120)
The sign `1` has the code 49. So the score is $49 - 33 = 16$, and the chance of a wrong letter is
$$ 10^{-16/10} = 10^{-1.6} \approx 0.025, $$
which is about 1 in 40. The read has 27 letters with this sign. Their doubts add up to $27 \times 0.025 \approx 0.68$, and two of them turned out to be wrong. That is more than expected, and chance does it now and then.
:::

## The program

The program does the same for four signs. The new tool is `math.Pow`: `math.Pow(10, 3)` gives 10 to the power 3, which is 1,000. In `Printf`, `%c` shows a code as its sign.

```go file=examples/F6/c09sign/main.go region=chance
// chance gives the chance that a letter with this score is wrong.
func chance(score int) float64 {
    return math.Pow(10, -float64(score)/10)
}

func main() {
    for _, sign := range "+5?I" {
        score := int(sign) - 33
        fmt.Printf("%c  %d - 33 = %d   chance %.4f\n",
            sign, sign, score, chance(score))
    }
}
```

```text file=examples/F6/c09sign/session.txt region=run
$ go run .
+  43 - 33 = 10   chance 0.1000
5  53 - 33 = 20   chance 0.0100
?  63 - 33 = 30   chance 0.0010
I  73 - 33 = 40   chance 0.0001
```

| Line | What the machine does | What the boxes hold for the sign `5` |
| --- | --- | --- |
| `range "+5?I"` | takes one sign after another | `sign` holds the code 53 |
| `score := int(sign) - 33` | takes 33 away from the code | `score` holds 20 |

A text is a row of numbers, and you can calculate with them. `5` is a sign with the code 53, and here it means the score 20. It does not mean five.

**One line to change.** Put `"!"` in place of `"+5?I"`. Which chance does the program print, and what does it say about such a letter?

## Where the machine gets its doubt

A score is worth something only if it is honest. To find out, let the machine read DNA whose letters are known, collect all letters with the score 20, and count how many are wrong. It should be about one in a hundred. The authors of phred did such a test, and their scores told good letters from poor ones well [@ewing1998].

Still, a score is a forecast. In a test of a machine of the kind that read our virus, the scores were a useful guide to the errors and not a perfect one [@schirmer2015].

::: check chk:f6-09-decode
A read has the signs `?I5`. Give the three scores and the three chances, without a computer.
:::
