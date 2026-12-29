---
title: Exercises
---

Take a pencil before you take the keyboard. The programs that you change are in the folders `c09...` of the examples, and the reads are those of phage lambda [@foley2023].

::: exercise exr:f6-09-four-signs {level=1 kind=computation}
A read of four letters has the signs `I5+?`.

1. Write the score and the chance of a wrong letter for each sign.
2. How many wrong letters do you expect in the read?
3. Which one letter brings most of the sum?
:::

::: exercise exr:f6-09-three-poor-letters {level=1 kind=computation}
Say what this program prints, before you run it. The codes are `/` 47, `-` 45, `3` 51, `>` 62, `A` 65, `B` 66, `F` 70.

```go file=examples/F6/c09poor/main.go region=poor
poor := 0
for i, sign := range "3>AB-FF/" {
    score := int(sign) - 33
    if score < 20 {
        poor++
        fmt.Println("letter", i+1, "has the score", score)
    }
}
fmt.Println(poor, "poor letters")
```
:::

::: exercise exr:f6-09-broken-read {level=1 kind=data}
A download stopped too early. The program `c09count` answers:

```text file=examples/F6/c09count/session.txt region=broken
$ go run . part.fastq
broken read: "@SRR22857920.2 2/2"
exit status 1
```

1. Which read is damaged, and is it the first one of the file?
2. The file `part.fastq` has 6 lines. Which lines of the damaged read are there, and which are missing?
3. Would a program that divides the number of lines by four have told you?
:::

::: exercise exr:f6-09-twice-as-good {level=1 kind=estimation}
A friend says: "My new reads have the score 40 and yours have 20, so mine are twice as good."

1. How many wrong letters does your friend expect in 1,000 letters, and how many do you?
2. Correct the sentence.
:::

::: exercise exr:f6-09-forgot-to-subtract {level=1 kind=context}
This function should add the chances of a read. The program that uses it prints `1000 of 1000 reads are good`.

```go file=examples/F6/c09forgot/main.go region=forgot
func wrongLetters(scores string) float64 {
    sum := 0.0
    for _, code := range scores {
        sum += math.Pow(10, -float64(code)/10)
    }
    return sum
}
```

1. Find the fault.
2. Which score and which chance does the function use for the sign `+`?
3. Give one test, with a sum worked out by hand, that would have caught it.
:::

::: exercise exr:f6-09-longest-read {level=2 kind=derivation}
All letters of a read have the same score $Q$, and the read has $L$ letters. Our rule keeps it when fewer than one wrong letter is expected.

1. Show that the rule keeps the read when $Q > 10 \log_{10} L$.
2. Which score does a read of 154 letters need, and which score a read of 1,540 letters?
3. Say the result without a formula.
:::

::: exercise exr:f6-09-letters-that-stay {level=2 kind=computation compute=true}
The rule keeps 768 whole reads, and 954 reads when the adapter is cut first. Change the program `c09keep` so that it counts letters and not reads, for the limit 1.

1. Predict which of the two ways keeps more letters. Then run it.
2. Explain the result to somebody who wants as many letters as possible.
:::

::: exercise exr:f6-09-somebody-elses-function {level=2 kind=context}
A colleague left this function with no comment and with the name `f`.

```go file=examples/F6/c09tail/main.go region=tail
func f(letters, scores string) string {
    n := len(scores)
    for n > 0 && scores[n-1] < '5' {
        n--
    }
    return letters[:n]
}
```

1. What does it do? Follow it by hand for `f("GATTACA", "II+III/")`.
2. What does it give for `f("GATTACA", "IIII+-/")`?
3. Which score stands behind the sign `'5'`?
4. Give the function a name and one line of comment.
:::

::: exercise exr:f6-09-few-carry-most {level=2 kind=data compute=true}
The 1,000 reads promise 530.8 wrong letters. Write a program that counts the letters with a score below 20 and adds up their chances.

1. What share of the 154,000 letters are they?
2. What share of the wrong letters do they carry?
3. What does this say about the plan "cut the poor letters off"?
:::

::: exercise exr:f6-09-a-human-genome {level=2 kind=estimation}
A human genome has about 3.1 billion letters [@nurk2022]. A laboratory reads each letter 30 times, on average, at the score 30.

1. How many wrong letters are in the file?
2. How many wrong letters lie over one place, on average?
3. Why can the laboratory still find the true letter at almost every place?
:::

::: exercise exr:f6-09-twelve-letters-by-chance {level=2 kind=estimation}
The adapter in our reads is found by its first twelve letters, `CTGTCTCTTATA`.

1. Suppose that the four letters are equally common and independent. What is the chance that twelve given letters stand at one given place?
2. How often do you expect the twelve letters by chance in 1,000 reads with 143 possible starts each?
3. A colleague searches for the first three letters only, `CTG`. How many false hits do you expect in one read, and what does this do to the virus?
:::

::: exercise exr:f6-09-judge-the-average {level=2 kind=data}
A report says: "All reads have an average score of 30 or more. So the chance of a wrong letter is below 1 in 1,000, and a read of 154 letters has fewer than 0.154 wrong letters."

1. Read 171 has the average 30.2 and 1.77 expected wrong letters. Which step of the report fails?
2. Of our reads, 891 have an average of 30 or more, and 123 of these have an expected number of 1 or more. What share is that?
3. Write one better sentence for the report.
:::

::: exercise exr:f6-09-back-to-a-score {level=2 kind=computation compute=true}
The 154,000 letters bring 530.8 wrong ones. Write a function `scoreOf` that turns a chance back into a Phred score, with `math.Log10`.

1. Work out by hand between which two round scores the answer lies.
2. Which score belongs to the average chance of a letter?
3. The average of all the scores is 35.2. Why are the two not equal?
:::

::: exercise exr:f6-09-cut-the-poor-end {level=3 kind=computation compute=true}
After the adapter is cut, you could also take letters away from the end while their score is below a limit.

1. Write the function `trimEnd` and test it on two reads whose answer you know.
2. Cut the adapter, then trim with the limits 0, 15, 20, 25 and 30, and then apply our rule. Count the reads and the letters that stay.
3. Does this change more or less than the cut of the adapter did? Say why.
:::

::: exercise exr:f6-09-promise-and-truth {level=3 kind=data compute=true}
Do the scores keep their promise?

1. Cut the adapter. Find the place of each read in the genome by its middle 25 letters, on either strand, and count the letters in which the whole cut read differs from the genome. Set reads with more than 15 differences aside.
2. Add the chances of the same reads. Compare the sum with the count.
3. Give at least three reasons why the count can be larger than the sum even when all the scores are honest. Look at the places 37,742 and 37,589, and at the last letters of some reads.
:::
