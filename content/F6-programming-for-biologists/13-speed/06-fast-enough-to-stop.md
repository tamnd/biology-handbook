---
title: Fast enough to stop
---

A gardener has a bed of three square metres and a spade. A neighbour offers to teach them to drive a tractor. The tractor is faster. It would also take a week to learn, and the bed is dug by noon.

Speed is a cost and a gain, like all other things in a project. So here are three questions, and their order matters.

**1. Is it right?** A fast wrong answer is a wrong answer. Write the slow and plain program first, the one that you can follow by hand, and test it. Then keep it. When the fast one comes, the slow one is its best test, because it gives a known answer for each input that you like. This is the heart of the test of our table. It goes through all 1,000 words. `strings.Index` is the slow walk that comes with Go. It gives the first place of a word, or -1.

```go file=examples/F6/c13table/main_test.go region=same
table := makeTable(genome, 25)
for _, word := range words {
    place, there := table[word]
    if !there {
        place = -1
    }
    if want := strings.Index(genome, word); place != want {
        t.Errorf("%s: place %d, want %d", word, place, want)
    }
}
```

The test does not only compare the counts, 835 and 835. It compares each place. Two programs can agree in a sum and differ in its parts.

**2. Is it slow?** Measure, with real data, as in @sec:measure-before-you-change. A program that ends before you have put down your cup is fast enough. Our slide needed half a second for lambda. For this question no other program was necessary.

**3. Does it matter?** Compare your hours with the hours of the machine. The computer can work while you sleep. An example with made-up numbers: a faster program takes you 6 hours to write and test, and it saves 10 minutes in each run. It pays after 36 runs. If you need two runs, let the slow one work through the night.

One choice is easy to forget. Do you need a million reads? Volume F4 showed that the error of a mean falls with the square root of the number of values. A random part of the data may answer your question in a hundredth of the time. Take a random part, and not the first lines of the file: the first reads of a run all come from one corner of the glass.

There is one more way, and it is often the best. Somebody has solved your task before, tested it with many data, and given it away. For the place of reads in a genome use a known program such as BWA [@li2009], and cite it. Your own small program is still useful. It lets you check a few cases by hand and see that you used the big one in the right way.

::: check chk:f6-13-does-it-pay
A program runs for 40 minutes, once a week. You could make it run for 10 minutes, with 8 hours of work. After how many weeks have you got your hours back? What if you have to be at the desk only to start it?
:::
