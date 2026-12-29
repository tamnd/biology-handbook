---
title: Solutions
---

## Are you ready?

::: answer chk:f6-06-ready
1. Into `share` the number 0, and into `err` an error value with a message: the letter N at place 7 is not A, C, G or T.
2. A `float64` stores most decimal numbers only nearly. Two ways to the same number can differ in the last digits.
3. With `for _, c := range cases`. In each round `c` holds a copy of one struct, and you reach its fields with `c.name` and so on.
:::

## Check yourself

::: answer chk:f6-06-errorf-or-fatalf
Two. The first reports the error. The test goes on, `got` holds 0, and so the second message says that it got 0 and wanted 0.5.
:::

::: answer chk:f6-06-which-days
When neither the night nor the day is below the base. Then no temperature is lifted.
:::

::: answer chk:f6-06-blind-case
Now C and T are counted. TAA has one T of three letters and gives 0.333 in place of 0: it fails. GCC has two C's and gives 0.667 in place of 1: it fails. TTAGGG has two T's of six and gives 0.333 in place of 0.5: it fails. ATG has one T of three and gives one third, which is what is wanted: it passes for a wrong reason.
:::

::: answer chk:f6-06-edges-of-warmth
For example: a warm day, 12 and 24, wants 8. A cold night, 4 and 20, wants 5. A day that is cold throughout, 2 and 8, wants 0. A night of exactly 10 and a day of 20 wants 5.
:::

::: answer chk:f6-06-feeder-faults
By hand: 42 visits; the busiest hour starts at 9:00, with 14; before 9:00 there were 12 visits, which is 28.6 percent of 42. The program printed this:

```text file=examples/F6/c06feeder/session.txt region=run
$ go run .
visits: 42
busiest hour: 11
before 9:00: 40.0%
```

- `total` begins at `i := 1` and leaves out the first hour. The output shows 42 all the same, because nobody came at 6:00. A test with `[]int{4, 1}` wants 5 and gets 1.
- `busiestHour` compares visits with `best`, which is the place of an hour. It must compare them with `visits[best]`. A test with `[]int{1, 9, 3}` wants 7 and gets 8.
- `percentBefore` divides by the late visits and not by all. A test with `[]int{1, 3}` and the hour 7 wants 25. It gets 0 while the fault in `total` is still there, and 33.3 after its repair. One fault had changed the face of another, so repair one thing at a time.
:::

::: answer chk:f6-06-rule-for-share
For example: the share is never below 0 and never above 1. It does not change when you turn the order of the letters round.
:::

::: answer chk:f6-06-three-holes
(a) is an input that nobody thought of. (b) is a mistake that the test shares with the program: an egg has about \qty{60}{g}, and 60 came from the same wrong note both times. (c) is a question that was not asked.
:::

::: answer chk:f6-06-two-filters
100 of the 10,000 pass the first check, and 1 of 50 of these passes the second: 2 faults are left. This assumes that the second check is as good at those faults that the first one missed as at all others. If both are blind to the same kind of fault, more than 2 are left.
:::

## Recall

::: answer chk:f6-06-recall
1. It finds text that breaks the rules of the language, such as a missing quotation mark or a name that does not exist. It does not find a false sentence or a wrong number.
2. The machine stores 0.1 and 0.2 only nearly, in twos and not in tens. Compare the distance of the two numbers with a small number such as `1e-9`.
3. From 0 to 11.
4. No values have no mean. A 0 would look like a measured 0.
5. The plant is the unit that you want to say something about. Many readings of one leaf tell you about this leaf and about the instrument.
:::

## Problems

::: answer exr:f6-06-read-the-ratio
The count stopped at 1; the division is missing; the count was divided by 5 in place of 6.
:::

::: solution exr:f6-06-read-the-ratio
0.1667 is one sixth: only one letter was counted, as with `count = 1`. 3 is the right count without the division. 0.6 is three fifths: the length was taken one too small, as with `len(s)-1`.
:::

::: answer exr:f6-06-codon-distances
1, 3, 2, 1, and no distance.
:::

::: solution exr:f6-06-codon-distances
ATG and ATA differ in the last letter. ATG and TAC differ in all three. GCC and CCG share the middle C and differ in the two others. GATTACA and GATCACA differ in the fourth letter. ATG and ATGA have different lengths, so the Hamming distance is not defined, and `hammingDistance` gives an error.
:::

::: answer exr:f6-06-three-spring-days
First reading: 6, 3 and -4, together 5. Second reading: 6, 4 and 0, together 10.
:::

::: solution exr:f6-06-three-spring-days
First day: the mean of 12 and 20 is 16, which is 6 above the base in both readings. Second day: the mean of 8 and 18 is 13, so 3; with the floor the mean of 10 and 18 is 14, so 4. Third day: the mean of 3 and 9 is 6, so -4; with the floor both count as 10, so 0. The first day is a poor test, because both readings give 6. The second day tells the two readings apart, and the third shows whether the answer can become negative.
:::

::: answer exr:f6-06-tests-for-mean
For example `{2, 4, 9}` wants 5, `{7}` wants 7, `{1, 2}` wants 1.5, and `{}` wants an error.
:::

::: solution exr:f6-06-tests-for-mean
The first is a usual case, and 15 / 3 is done in the head. A single value is the smallest slice that has a mean. With whole numbers 3 / 2 is 1, so 1.5 finds this fault. The empty slice must be refused.
:::

::: answer exr:f6-06-fruit-classes
99.9 small, 100 medium, 200 medium, 200.1 large. Refuse 0 and everything below it.
:::

::: solution exr:f6-06-fruit-classes
Each edge needs the value on the edge and one close to it on the other side. The value 100 finds `<=` in the place of `<`, and 200 finds `<` in the place of `<=`. The values 99.9 and 200.1 find limits that were typed wrongly by a little. No mango has a mass of 0 or less, so such a value is a mistake of the balance or of the typist, and the function should give an error.
:::

::: answer exr:f6-06-which-test-catches
GCC finds all four. It does not find a version that counts every letter, and TAA finds that one.
:::

::: solution exr:f6-06-which-test-catches
| Version | TCGA, 0.5 | GCC, 1 | TAA, 0 | TTAGGG, 0.5 |
| --- | --- | --- | --- | --- |
| counts only G | 0.25, found | 0.33, found | 0 | 0.5 |
| counts A and T | 0.5 | 0, found | 1, found | 0.5 |
| divides by 4 | 0.5 | 0.75, found | 0 | 0.75, found |
| count is set to 1 | 0.25, found | 0.33, found | 0 | 0.17, found |

GCC finds the most, because all of its letters must be counted, and it has both kinds.
:::

::: answer exr:f6-06-cannot-fail
The wanted answer comes from the function itself. Write `want := 5.0`, worked out by hand.
:::

::: solution exr:f6-06-cannot-fail
The test calls the same function twice with the same input. The two results are equal whatever the function computes. With `want := 5.0` the test fails and says that it got 2.
:::

::: answer exr:f6-06-flea-heart
45 beats in \qty{15}{s} are 180 beats in one minute.
:::

::: solution exr:f6-06-flea-heart
\qty{15}{s} is a quarter of a minute, so 4 times 45 = 180. The test compares with 180, and a second test calls `beatsPerMinute(45, 0)` and fails when `err` is `nil`. Then the function:

```go file=examples/F6/c06solpulse/main.go region=pulse
// beatsPerMinute turns a count of beats in some seconds into beats
// in one minute. It gives an error when no time has passed.
func beatsPerMinute(beats, seconds float64) (float64, error) {
    if seconds <= 0 {
        return 0, fmt.Errorf("no time to count in: %g s", seconds)
    }
    return beats / seconds * 60, nil
}
```

Both tests pass. Without the first three lines the function would divide by 0 and report an infinite pulse.
:::

::: answer exr:f6-06-stranger
The place of the first value that is smaller than the one before it, counted from 0, and -1 when there is none. A good name is `firstLoss`.
:::

::: solution exr:f6-06-stranger
The loop begins at 1, because the first value has none before it. The program prints for the three slices:

```text file=examples/F6/c06solstranger/session.txt region=run
$ go run .
3
-1
-1
```

So the first bird has lost mass on the fourth morning, whose place is 3. Four cases for the table:

- 2, 5, 9, 8 wants 3, with the loss at the end;
- 5, 4, 6, 2 wants 1, because the first loss counts and not the second;
- 3, 3, 4 wants -1, because an equal mass is no loss;
- the empty slice wants -1.
:::

::: answer exr:f6-06-shortest-way
Use the third rule twice, once for the way from $x$ to $y$ over $z$, and once for the way from $z$ to $y$ over $x$.
:::

::: solution exr:f6-06-shortest-way
The third rule holds for any three sequences, in any roles. The way from $x$ to $y$ over $z$ gives $d(x, y) \le d(x, z) + d(z, y)$, so $d(x, z) \ge d(x, y) - d(y, z)$. The way from $z$ to $y$ over $x$ gives in the same way $d(x, z) \ge d(y, z) - d(x, y)$. One of the two right sides is the difference without its sign, and this is the claim.

So CCAATT is at least 5 - 1 = 4 away from the tag of pond 1, and you need not compare the two at all.
:::

::: answer exr:f6-06-two-wrong-letters
At least 5 for two wrong letters, and at least $2k + 1$ for $k$.
:::

::: solution exr:f6-06-two-wrong-letters
Let $x$ be the right tag, $z$ another tag, and $p$ the piece with at most $k$ wrong letters, so $d(x, p) \le k$. The third rule gives $d(x, z) \le d(x, p) + d(p, z)$, so $d(p, z) \ge d(x, z) - k$. If the tags are at least $2k + 1$ apart, then $d(p, z) \ge k + 1$, which is more than $d(x, p)$. For $k = 2$ this needs a distance of 5, and for $k = 1$ it is the 3 of the chapter.
:::

::: answer exr:f6-06-all-in-a-day
About \qty{1}{ms}, \qty{1}{s} and 18 minutes. The greatest length in one day is 23.
:::

::: solution exr:f6-06-all-in-a-day
There are $4^{10}$, about a million words of 10 letters, which take a thousandth of a second. There are $4^{15}$, about $1.07 \times 10^{9}$ words of 15 letters: about \qty{1}{s}. For 20 letters it is $4^5 = 1024$ times as long, 1,100 seconds or 18 minutes. A day has 86,400 seconds, so $8.64 \times 10^{13}$ words. $4^{23}$ is $7.0 \times 10^{13}$, which fits, and $4^{24}$ is $2.8 \times 10^{14}$, which does not. A gene of 1,000 letters is far outside of all this. Test it on all short words and on some long pieces.
:::

::: answer exr:f6-06-two-claims
The first says too much. The second is good evidence, for one set of data.
:::

::: solution exr:f6-06-two-claims
1. The number of tests says little, and "all pass" is about their inputs only. A better sentence says which known answers, edges and rules they compare with.
2. Here the wanted answer has a source of its own: other people and other software. That is worth more than many tests by the same author. It is still one set of data, and two programs that share a wrong definition agree and are both wrong.
:::

::: answer exr:f6-06-rules-for-mean
For example: the mean is never below the smallest value and never above the largest; the order does not matter; when each value grows by $c$, the mean grows by $c$.
:::

::: hint exr:f6-06-rules-for-mean
Make slices of three numbers with three loops from -5 to 5, as `allCodons` does with letters. For the first rule, look for the smallest and the largest of the three with `if`, and allow a distance of `1e-9` at both ends. For the rule about the order, compare the mean of `{a, b, c}` with the mean of `{c, a, b}`. For the third, add 7 to each. A mean that always gives the first value keeps two of the three rules, so keep a known answer too.
:::

::: answer exr:f6-06-lost-letter
The piece now begins with AAAGGT, at distance 3 from AAGAGG, although only one thing went wrong.
:::

::: hint exr:f6-06-lost-letter
AAGAGGTTACG without its third letter is AAAGGTTACG. After the lost letter each place compares two letters that never belonged together. A better distance would count the smallest number of steps from one word to the other, where a step changes, adds or removes one letter. Test on small words whether it keeps the three rules: how many steps from ATG to AG, and how many back?
:::
