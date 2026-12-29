---
title: Exercises
---

Take a pencil before you take the keyboard. Say first what a program will print, then run it. All masses of beans and all pots here are made up.

::: exercise exr:f6-03-water-the-pots {level=1 kind=computation}
Five pots have soil of different dryness. Write down the five lines that this loop prints.

```go file=examples/F6/c03water/main.go region=loop
for pot := range 5 {
    drySoilPercent := 20 * pot
    if drySoilPercent > 60 {
        fmt.Println("pot", pot, "gets much water")
    } else if drySoilPercent >= 40 {
        fmt.Println("pot", pot, "gets some water")
    } else {
        fmt.Println("pot", pot, "waits")
    }
}
```

1. Fill in a table with the columns `pot`, `drySoilPercent` and the words that are printed.
2. Which pots change if you write `>= 60` in place of `> 60`?
:::

::: exercise exr:f6-03-zero-percent {level=1 kind=context}
A colleague counts G and C in the first 48 letters of phage lambda. By hand they found 24. The program ends with this line:

`fmt.Println(gc/len(dna)*100, "percent of the letters are G or C")`

It prints `0 percent of the letters are G or C`.

1. How can you see from the output that something is wrong, before you look at the program?
2. In which order does the machine do the two calculations, and what does the first one give?
3. Repair the line.
:::

::: exercise exr:f6-03-read-the-message {level=1 kind=data}
A program should print "a whole bean" when the box `holes` contains 0. One of its lines is `if holes = 0 {`. The compiler answers:

```text file=examples/F6/c03seed/session.txt region=equal-run
$ go run main.go
# command-line-arguments
./main.go:8:11: syntax error: cannot use assignment holes = 0 as value
```

1. At which line and at which sign of that line should you look?
2. What did the person mean, and what did they write?
3. Did the program run at all?
:::

::: exercise exr:f6-03-count-the-rounds {level=1 kind=computation}
A program has these four loops, one after another. In each round of each loop it adds 1 to the box `rounds`.

- Loop A: `for i := 0; i < 6; i++`
- Loop B: `for i := 1; i <= 6; i++`
- Loop C: `for i := 6; i < 6; i++`
- Loop D: `for i := 0; i < 6; i += 2`

1. How many rounds does each loop make?
2. The last line prints the number in `rounds`. Which number is it?
:::

::: exercise exr:f6-03-exactly-at-the-limit {level=1 kind=data}
Two students use the drawer of 10,000 made-up beans and the limit 350 mg. One counts 4,983 heavy beans, the other 5,016. Both programs run without a message.

1. The two programs differ in one sign. Which?
2. How many beans have a mass of exactly 350 mg?
3. Write one sentence for a report that leaves no doubt about these beans.
:::

::: exercise exr:f6-03-middle-size {level=2 kind=computation compute=true}
For a fair test of two soils you want beans of a middle size, from 300 to 400 mg, with both ends included.

1. Of the 301 possible masses, how many lie in this range? Estimate the number of such beans among 10,000.
2. Change the program with the drawer so that it counts them.
3. A friend writes `||` in place of `&&`. What does their program count?
:::

::: exercise exr:f6-03-to-a-billion {level=2 kind=estimation compute=true}
One bacterium divides, its two offspring divide, and so on. Assume that each doubling takes 20 minutes and that nothing runs out.

1. Write a loop that doubles a box `cells` until it holds at least 1,000,000,000, and that counts the doublings.
2. Estimate the answer by hand first. Use that ten doublings give 1,024, which is about 1,000.
3. After how many hours is that? Why does no dish in a laboratory go on like this?
:::

::: exercise exr:f6-03-a-colleagues-loop {level=2 kind=context}
A colleague is on holiday and left you this loop without any comment. The box `dna` holds the 48 letters of phage lambda from @sec:a-walk-along-dna, and the last line of the program prints `best`.

```go file=examples/F6/c03stretch/main.go region=loop
here, best := 1, 1
for i := 1; i < len(dna); i++ {
    if dna[i] == dna[i-1] {
        here++
    } else {
        here = 1
    }
    if here > best {
        best = here
    }
}
```

1. Follow the first eight letters by hand. Write down `here` and `best` after each round.
2. What does the loop find? Give the two boxes better names.
3. Here the walk begins with `i := 1`. Is that a fault?
4. What does it print for the 48 letters?
:::

::: exercise exr:f6-03-lightest-bean {level=2 kind=context compute=true}
This loop looks for the lightest bean of the drawer.

```go file=examples/F6/c03falsesmallest/main.go region=loop
smallestMilligrams := 0
for seed := range 10000 {
    massMilligrams := 200 + seed*93%301
    if massMilligrams < smallestMilligrams {
        smallestMilligrams = massMilligrams
    }
}
```

The program ends with the words `the lightest bean has 0 mg`.

1. Why can the answer not be true?
2. Follow the first three rounds. Why does the box never change?
3. Repair the loop by changing one number, and say which answer you expect.
:::

::: exercise exr:f6-03-beans-in-a-bed {level=2 kind=computation compute=true}
A bed is 200 cm long. You sow one bean at each 25 cm, and one bean stands at each end.

1. How many gaps and how many beans are there?
2. Write a loop whose box `place` goes along the bed in steps of 25, and that counts the beans.
3. How many beans does it count with `<` in place of `<=`, and which one is missing?
:::

::: exercise exr:f6-03-boxes-of-a-tray {level=2 kind=computation}
Do the loop of the tray with a pencil. The beans 0 to 6 have 200, 293, 386, 479, 271, 364 and 457 mg. Bean 4 has a hole. A bean is sown if it is whole and heavier than 350 mg. This tray is full with 3 beans.

1. Make a table with a line for each round and the columns `seed`, `pickedUp`, `sown` and "continue or break?".
2. What do `pickedUp` and `sown` hold at the end?
3. Which bean is never picked up?
:::

::: exercise exr:f6-03-mendel-by-a-rule {level=2 kind=data compute=true}
Mendel counted 5,474 round and 1,850 wrinkled peas, 7,324 in all [@mendel1866]. Write a loop over 7,324 made-up peas in which each fourth pea is wrinkled and all others are round.

1. How many round and wrinkled peas does your program count?
2. Compare with the numbers of Mendel. How far apart are they?
3. A friend says: "The program gives nearly the numbers of Mendel, so it shows how inheritance works." What do you answer?
:::

::: exercise exr:f6-03-same-for-all {level=2 kind=context}
In a report you read: "The seeds were sorted by a computer program, which treats each seed in exactly the same way. The result is therefore free of errors."

1. Which part of this claim is right?
2. Give two faults from this chapter that such a program could have, and that give no message.
3. What would you ask the authors to add to the report?
:::

::: exercise exr:f6-03-find-a-word {level=3 kind=data compute=true}
In DNA, the three letters ATG often stand where the message for a protein begins. Write a program that walks along the first 48 letters of phage lambda and prints where the word ATG begins, counted as a biologist counts.

1. A word of three letters needs `dna[i]`, `dna[i+1]` and `dna[i+2]`. What is the largest `i` that is allowed?
2. Write the loop with its condition, and run it.
3. Check the program with the texts `ATGCCC` and `CCCATG`. Why these two?
4. Does a hit show that a gene begins there?
:::

::: exercise exr:f6-03-map-of-the-tray {level=3 kind=data compute=true}
A tray has 8 rows with 12 places. The beans 0 to 95 of the drawer lie in it, row by row. Print a map with the sign `#` for a bean heavier than 350 mg and `.` for a lighter one, and the number of heavy beans below it.

1. A loop can stand inside another loop. Which one goes over the rows, and how often does the inner line run in all?
2. Write the number of the bean with `row` and `column`.
3. Estimate the number of heavy beans, then run the program.
4. Look at the map. Does the pattern look like chance? What does it tell you about the rule that made the masses?
:::
