---
title: One step too many
---

You plant beans along a string of \qty{100}{cm}, one bean at each \qty{10}{cm}. How many beans do you need? Many people say ten. Walk along the string: there is one at 0, one at 10, one at 20, and the last at 100. That makes eleven. There are ten gaps, and there is one bean more than there are gaps.

In a loop this mistake shows at the two ends: the first round and the last one. This program is the walk along `ATGCGA` with one new sign, `<=` in place of `<`:

```go file=examples/F6/c03toofar/main.go region=line
for i := 0; i <= len(dna); i++ {
```

```text file=examples/F6/c03toofar/session.txt region=run
$ go run .
panic: runtime error: index out of range [6] with length 6

goroutine 1 [running]:
main.main()
    /home/reader/toofar/main.go:12 +0xf0
exit status 2
```

Read the letter. The first line has the reason: `index out of range [6] with length 6`. The text has 6 letters, and someone asked for the one with index 6. There is no such letter, since the indexes go from 0 to 5, as @fig:f6-03-one-step-too-many shows. The word `panic` means that the program met something at which it could not go on, and it stopped at once. Further down stands the address in your text, `main.go` with a line number: the line in which the letter was read. The line with `goroutine` and the number with `0x` help people who build large programs, and you can leave them aside.

This time the compiler said nothing. The grammar was right, and the fault came out only during the run, in the seventh round.

::: figure fig:f6-03-one-step-too-many {fig=f6-03-one-step-too-many width=1 alt="A strand of DNA as a row of six boxes with the letters A T G C G A, the 5' end on the left and the 3' end on the right. Above the boxes stand the numbers 1 to 6, marked letter, for people. Below the boxes stand the numbers 0 to 5, marked index, in Go. After the last box follows an empty dashed box with the index 6 below it, marked no letter here."}
Two ways of counting on one strand. The number of a letter for people is the index in Go plus 1. The index 6 is one step past the end.
:::

::: example ex:f6-03-where-is-letter-n (From one way of counting to the other)
A paper says that a mutation is at letter 4 of `ATGCGA`. In Go this is `dna[3]`, because $4 - 1 = 3$. It is a C: in @fig:f6-03-one-step-too-many the C has a 4 above it and a 3 below.

Your program finds something at index 5 and you want to report it. For people this is letter $5 + 1 = 6$, the last A.

In a text with $n$ letters, letter $n$ has index $n - 1$. So a loop over all indexes begins at 0 and goes on as long as `i < n`.
:::

## The step that is silently missing

The panic was a kind mistake, because it told you. The one at the other end keeps quiet. A biologist counts from 1, so it feels natural to begin the loop with `i := 1`. The six letters are new ones, and the rest of the loop is as before.

```go file=examples/F6/c03falsestart/main.go region=loop
dna := "GCATTA"
gc := 0
for i := 1; i < len(dna); i++ {
```

It prints `1 of 6 letters are G or C`. Count by hand: G and C are both there, so the answer is 2. The program missed the G, because the G has index 0 and the walk began at 1. No message, and a number that looks reasonable.

There is a mean detail. With the letters of the last program, `ATGCGA`, this faulty loop gives 3, which is right, because the letter that it misses is an A. One test that comes out right does not prove the loop. Choose a test with something to find at the first place and at the last place.

Two habits catch most of these faults:

- Ask what the box `i` holds in the first round and in the last round.
- Try the loop on a short text with the thing that you look for at both ends, such as `GAAAAC`.

And when you need each thing once, let `range` do the counting: there is no limit to write, so there is none to get wrong.

::: check chk:f6-03-first-and-last
A loop should print the letters 10 to 20 of a gene, counted as a biologist counts, both included. Which index is the first and which the last? How many letters are printed?
:::
