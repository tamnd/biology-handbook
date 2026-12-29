---
title: Measure before you change
---

A student carries water from a well to a garden, and the work takes too long. So they buy a wider watering can. The day is still too long, because most of it went into the way to the well. Nobody had looked at a watch.

The search of the last section has four parts. It reads two files, it joins the lines of the genome to one long text, it makes the table, and it looks up the words. The whole takes about a third of a second. You want to make it faster. Where do you begin? Write your guess down before you read on.

Now put a watch on each part. `time.Now()` gives the time at this moment, and `time.Since(start)` gives the time that has gone by since `start`. Both come from the kit `time`.

```go file=examples/F6/c13parts/main.go region=part
start = time.Now()
genome := joinPlus(lines[1:]) // without the line of the name
fmt.Println("join the lines:", time.Since(start))
```

`lines[1:]` leaves out the first line of the file, which holds the name. The other three parts have the same two lines around them.

```text file=examples/F6/c13parts/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
read the files: 6.112605ms
join the lines: 286.324117ms
make the table: 52.183104ms
look up the words: 29.420086ms
835 of 1000 words found
```

The `ms` is a thousandth of a second. The surprise stands in the second line. Neither the reading of the files nor the table takes the most time. Joining 809 lines of text takes 286 of 374 ms, about three quarters of the whole. Did you guess it? We did not. That is why you measure. @fig:f6-13-time-parts shows the four parts, and what one repair will do to them.

::: figure fig:f6-13-time-parts {fig=f6-13-time-parts width=1 alt="Two bars of time in milliseconds. Before: read 6, join 286, table 52, look up 29, together 374. After the repair: read 6, join 2, table 52, look up 29, together 90. The scale goes from 0 to 400."}
The parts of the time, before and after one repair. The numbers are rounded. The joining had the longest part, and only a repair of this part could change much.
:::

What takes so long there? Look at the first of these two functions.

```go file=examples/F6/c13parts/main.go region=join
// joinPlus puts the lines of a genome together with +=.
func joinPlus(lines []string) string {
    genome := ""
    for _, line := range lines {
        genome += line // a new text, as long as all lines so far
    }
    return genome
}

// joinBuilder does the same with a strings.Builder.
func joinBuilder(lines []string) string {
    var genome strings.Builder
    for _, line := range lines {
        genome.WriteString(line)
    }
    return genome.String()
}
```

A text in Go cannot be changed. So `genome += line` does not write behind the old text. It makes a new text and copies all letters into it, the old ones and the 60 new ones. For line 800 it copies about 48,000 letters to add 60. All together the machine moves about 20 million letters for a genome of 48,502. It is the party of @sec:count-the-steps-of-a-program again, in one short line: twice the genome, four times the copies. `strings.Builder` from Chapter 8 keeps free boxes at its end, and most lines are written once.

## One clock is not enough

You can run the program again and get other times. The machine has other work to do, and a clock that measures 2 ms is easily disturbed. So Go has a tool that repeats a small piece of work many times and gives a mean. It is called a benchmark, and it stands in a test file beside the tests of Chapter 6.

```go file=examples/F6/c13parts/main_test.go region=bench
func BenchmarkJoinPlus(b *testing.B) {
    lines, err := readLines(fasta)
    if err != nil {
        b.Fatal(err)
    }
    for b.Loop() {
        joinPlus(lines[1:])
    }
}
```

The name begins with `Benchmark`, and the box `b` has the type `*testing.B`. The lines before the loop prepare the work and are not counted. `for b.Loop()` goes round until the measurement is long enough, about one second if you say nothing else [@gotesting2026]. A second benchmark does the same for `joinBuilder`. You start them with `go test -bench .`, where the point means "all". The part after the bar `|` lets only the lines of the results through.

```text file=examples/F6/c13parts/session.txt region=bench-timed
$ go test -bench . | grep Benchmark
BenchmarkJoinPlus-2               30     213185015 ns/op
BenchmarkJoinBuilder-2           700       1814228 ns/op
```

Read the lines from left to right. The first one was repeated 30 times, and one round took 213,185,015 ns. There are a million nanoseconds in 1 ms, so this is 213 ms. The second one was repeated 700 times, with 1.8 ms for each round. The builder is about 118 times faster at this work. (The `-2` says how many cores the program could use.)

The first clock said 286 ms and the benchmark says 213 ms for the same work. Such differences are normal on a busy machine. Report a time as you report a leaf length: with the number of repeats, the spread, and the conditions. And do not trust a gain of a few percent.

## How much can one repair give?

After the repair the program needs $374 - 286 + 2 = 90$ ms, about a quarter of the time before. The joining got 118 times faster, but the whole only four times, because the other parts stayed as they were.

Now turn this around, before you begin a repair. Suppose that you had made the look-up of the words faster instead, so fast that it takes no time at all. You would save 29 of 374 ms, which is 8 %. No skill in the world gets more out of that part. So measure first, and work on the longest part. Then measure again, because now another part is the longest.

::: check chk:f6-13-largest-saving
A program needs 100 s: 5 s for reading, 80 s for comparing and 15 s for writing. You make the comparing ten times faster. How long does the program take? What if you had made the reading ten times faster?
:::
