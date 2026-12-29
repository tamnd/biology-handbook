---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Work out the wanted answer on paper before you run anything.

::: exercise exr:f6-06-read-the-ratio {level=1 kind=data}
Three versions of `gcFraction` run on TTAGGG, where 0.5 is wanted. The first gives 0.1667, the second 3 and the third 0.6. Name one fault for each version that would give this number.
:::

::: exercise exr:f6-06-codon-distances {level=1 kind=computation}
Work out the Hamming distance by hand.

1. ATG and ATA
2. ATG and TAC
3. GCC and CCG
4. GATTACA and GATCACA
5. ATG and ATGA
:::

::: exercise exr:f6-06-three-spring-days {level=1 kind=computation}
Three days for maize, with a base of \qty{10}{°C}. The nights have 12, 8 and \qty{3}{°C}, and the days have 20, 18 and \qty{9}{°C}. Work out the degree-days of each day and their sum, by both readings of @sec:the-test-before-the-code. Which day would you choose for a test, and why not the first?
:::

::: exercise exr:f6-06-tests-for-mean {level=1 kind=context}
Chapter 5 wrote `mean(xs []float64) (float64, error)`. Choose four cases for its table of tests, with the wanted answers. One of them must find the fault that the sum is divided as whole numbers, and one must be refused.
:::

::: exercise exr:f6-06-fruit-classes {level=2 kind=context}
A function `fruitClass(massGrams float64)` sorts mangoes. Below \qty{100}{g} it says "small", from \qty{100}{g} up to and including \qty{200}{g} "medium", and above that "large". Choose as few cases as you can so that each mistake at an edge is found: `<` in place of `<=`, or a wrong limit. Which masses should the function refuse?
:::

::: exercise exr:f6-06-which-test-catches {level=2 kind=data}
Four tests for `gcFraction` are ready: TCGA wants 0.5, GCC wants 1, TAA wants 0, and TTAGGG wants 0.5. Four faulty versions are ready too:

1. it counts only the G;
2. it counts A and T;
3. it divides by 4, whatever the length is;
4. it sets the count to 1 in place of adding 1.

Make a table of four rows and four columns, and write into each field what the version gives and whether the test finds the fault. Which test finds the most? Then think of a fault that this test does not find.
:::

::: exercise exr:f6-06-cannot-fail {level=2 kind=context}
A colleague is proud of this test. It passes, although the function under it is the first one of @sec:the-test-before-the-code, which gives 2 for this day.

```go file=examples/F6/c06solselfcheck/main_test.go region=self
func TestDegreeDaysItself(t *testing.T) {
    want := degreeDays(4, 20, 10)
    got := degreeDays(4, 20, 10)
    if got != want {
        t.Errorf("got %g; want %g", got, want)
    }
}
```

Why does it pass? Change one line so that the test can fail.
:::

::: exercise exr:f6-06-flea-heart {level=2 kind=computation}
The water flea *Daphnia magna* is so clear that you can see its heart beat under a microscope. In an example with made-up numbers you count 45 beats in \qty{15}{s}. Write a test for a function `beatsPerMinute(beats, seconds float64) (float64, error)` first, then the function, and then a second test for the case that no time has passed.
:::

::: exercise exr:f6-06-stranger {level=2 kind=data}
This function was found in a folder with the masses of young birds, weighed in their nest each morning. Its name says nothing.

```go file=examples/F6/c06solstranger/main.go region=stranger
func f(xs []float64) int {
    for i := 1; i < len(xs); i++ {
        if xs[i] < xs[i-1] {
            return i
        }
    }
    return -1
}
```

Go through it by hand for the slices 2, 5, 9, 8 and 3, 3, 4 and for an empty one. What does it compute, and what does -1 mean? Give it a better name, and write down four cases for a table of tests.
:::

::: exercise exr:f6-06-shortest-way {level=2 kind=derivation}
Use @prop:f6-06-differences-distance to show that $d(x, z)$ is never smaller than the difference between $d(x, y)$ and $d(y, z)$. CCAATT is at distance 1 from the tag of pond 2, and this tag is at distance 5 from that of pond 1. What do you know about CCAATT and pond 1 without a comparison?
:::

::: exercise exr:f6-06-two-wrong-letters {level=2 kind=derivation}
Tags with distance 3 from each other survive one wrong letter. How far apart must tags be so that a piece with two wrong letters still lies nearer to its own tag than to any other? Give the reason in the way of @sec:a-rule-for-every-input. Then give the rule for $k$ wrong letters.
:::

::: exercise exr:f6-06-all-in-a-day {level=2 kind=estimation}
Your computer can test a billion DNA words in a second. How long does it need for all words of 10, 15 and 20 letters? What is the greatest length that it can finish in one day? What does this say about a function for whole genes of 1,000 letters?
:::

::: exercise exr:f6-06-two-claims {level=2 kind=context}
Judge these two sentences from the methods part of a report.

1. "The program has 40 tests, all of which pass, so its results are correct."
2. "We ran the program on data of another laboratory and got their published mean of \qty{41.2}{mm}, which that laboratory had worked out with other software."
:::

::: exercise exr:f6-06-rules-for-mean {level=3 kind=derivation}
Find three rules that a mean keeps for every list of numbers. Think of the smallest and the largest value, of the order, and of what happens when you add the same number to each value. Write a property test for one of them that makes its own inputs with loops. Beware of `==` between two values of the type `float64`.
:::

::: exercise exr:f6-06-lost-letter {level=3 kind=context}
A machine that reads DNA sometimes loses a letter, and then all later letters move one place to the left. Take the tag AAGAGG followed by the piece TTACG, lose the third letter, and cut off the first six letters again. How far is this from the right tag? Try three more cases, and describe what a better distance for such errors would have to count. Which of the three rules should it keep?
:::
