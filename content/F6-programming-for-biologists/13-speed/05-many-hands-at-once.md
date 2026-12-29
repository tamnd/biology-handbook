---
title: Many hands at once
---

A class has to count the seeds in a sack. The teacher gives a cupful to each of four groups, and each group counts its own cup. At the end four numbers go on the board, and somebody adds them. This is about four times as fast as one group.

Now let the four groups share one piece of paper instead. A child reads the 57 on it, counts one seed, and writes 58. At the same moment another child has read the 57 too, and writes 58 too. Two seeds were counted, and the number grew by one.

Your computer probably has several cores, and each core can carry out a program on its own.

::: definition def:f6-13-parallel-program (Parallel program)
A **parallel program** splits its work between several workers that do their steps at the same time.
:::

In Go such a worker is called a goroutine. The word `go` before a call starts the function as a new worker, and the line after it goes on at once, without waiting. Let us make both classes, the bad one first.

## Four hands, one box

The task is to count the letters G and C in the genome of lambda. To give the workers enough to do, the program puts the genome 1,000 times in a row. One copy has 12,820 letters G and 11,362 letters C, so the right answer is 24,182,000.

```go file=examples/F6/c13race/main.go region=wrong
// countWrong counts G and C with four workers that share one box.
func countWrong(genome string) int {
    total := 0
    quarter := len(genome) / 4
    var group sync.WaitGroup
    for k := range 4 {
        part := genome[k*quarter : (k+1)*quarter]
        group.Go(func() { // start a worker, do not wait for it
            for _, letter := range part {
                if letter == 'G' || letter == 'C' {
                    total++ // all four write in this box
                }
            }
        })
    }
    group.Wait() // here the four come together again
    return total
}
```

A `sync.WaitGroup` is a list of workers that are not ready yet. `group.Go` puts a worker on the list and starts it. The worker is a function without a name, written on the spot between `func() {` and `}`. `group.Wait()` stops until the list is empty [@gosync2026]. Four workers take a quarter each. The program was started once and did the count three times.

```text file=examples/F6/c13race/session.txt region=run-timed
$ go run . lambda.fasta
23969925 letters G and C
23847291 letters G and C
23764726 letters G and C
```

Three runs, three numbers, and none of them is right. Between 212,000 and 418,000 letters have vanished. There was no error message. In another run on the same day one of the counts was right, and this is the worst of all: a test may pass today and fail tomorrow. @fig:f6-13-lost-count shows how a count is lost.

::: figure fig:f6-13-lost-count {fig=f6-13-lost-count width=1 alt="Three moments of the shared box total and two workers. First: total holds 57, and both workers read 57. Second: each worker holds 58 in its own hand. Third: both write 58, so total holds 58. A note says that two letters were counted and the box grew by one."}
Three moments of `total++`. It looks like one step, but the machine reads, adds and writes.
:::

::: definition def:f6-13-data-race (Data race)
A **data race** is a fault of a parallel program in which two workers use the same box at the same time, and at least one of them writes.
:::

You cannot find such a fault by staring at the numbers. But Go has a tool that watches the boxes while the program runs. `go run -race .` printed `WARNING: DATA RACE` for our program and named the line with `total++`. The program is several times slower under this watch, and it finds only the races that happen in this run [@gorace2026]. So use it with your tests.

## Each hand its own box

The repair is the good class: count in a cup of your own, and hand in the number at the end. For handing in, Go has the channel. `make(chan int)` makes one for whole numbers. `totals <- mine` sends, and `<-totals` waits until something comes and takes it. This time the workers do the slow search of @sec:a-program-that-runs-all-night. Each word is independent of all others, so nobody has to wait for a neighbour.

```go file=examples/F6/c13hands/main.go region=hands
// countFound gives each worker its own share of the words. A worker
// counts in its own box and sends its total through a channel.
func countFound(genome string, words []string, workers int) int {
    totals := make(chan int)
    for k := range workers {
        go func() {
            mine := 0
            for i := k; i < len(words); i += workers {
                if isThere(genome, words[i]) {
                    mine++
                }
            }
            totals <- mine // send
        }()
    }
    found := 0
    for range workers {
        found += <-totals // wait for the next total, and take it
    }
    return found
}
```

With four workers, worker 0 takes the words 0, 4, 8 and so on, and worker 1 takes 1, 5, 9. The box `mine` belongs to one worker. Only the last loop touches `found`, and it runs in one place.

```text file=examples/F6/c13hands/session.txt region=run-timed
$ go run . lambda.fasta lambda-reads.fastq
1 workers, 835 found, 382ms
2 workers, 835 found, 176ms
4 workers, 835 found, 225ms
8 workers, 835 found, 275ms
```

The count is 835 in each row. Each time is the shortest of 40 runs, because other work on the machine can make a run longer and never shorter. Two workers need about half the time of one. But four and eight workers gain nothing more. Our program was allowed to use two cores, and eight workers on two cores have to take turns.

There is a second limit. Part of the work cannot be split: somebody has to read the file and add the totals. Suppose that a program takes 100 minutes, and that 10 of them cannot be shared. With 9 workers the rest takes 10 minutes, so the whole takes 20. With 90 workers it takes 11. With any number of workers it stays above 10. This is the same thought as in @sec:measure-before-you-change: the part that you do not change sets the limit. It carries the name of Gene Amdahl, who wrote about it in 1967 [@amdahl1967].

So many hands give a constant factor, at best the number of cores. A better algorithm gave us a factor of 1,000 for the look-ups. Take the better algorithm first.

::: check chk:f6-13-share-the-work
Five workers have to find the longest of 10,000 reads. What does each of them keep in its own box, and what happens at the end?
:::

::: check chk:f6-13-hands-limit
A program of 60 minutes has 6 minutes that cannot be shared. How long does it take with 6 workers on 6 cores? What can no number of workers beat?
:::
