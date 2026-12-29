---
title: A known answer first
---

You want to weigh a hummingbird, and it has the mass of a small coin. Before the bird comes, you put a brass weight of \qty{5}{g} on the balance. The display says 5.00, and you trust the balance a little more. If it says 4.31, you are glad that no bird was on it.

A program can be checked in the same way, as @fig:f6-06-known-answer shows. Give it an input for which you know the answer from another source: from your own fingers and a pencil, from a book, or from an older program. Then compare.

::: figure fig:f6-06-known-answer {fig=f6-06-known-answer width=1 alt="Two rows that match. In the upper row a brass weight marked 5 g stands on a balance whose display shows 5.00, and an equals sign leads to the known answer 5. In the lower row the four letters T, C, G, A go into a box named gcFraction. Out of it comes 0.5, and an equals sign leads to the known answer 0.5, two of four."}
A balance is checked with a weight that you know, and a function with an input whose answer you know. The known answer must not come from the thing that you check.
:::

Take the function `gcFraction` from Chapter 4, Functions. It gives the share of the letters G and C in a piece of DNA. A good first input is short and has a job in a living thing. The bacterium *Thermus aquaticus* lives in hot springs. It has an enzyme, Taq I, that cuts DNA at the four letters TCGA [@skowron2017]. Count by hand: T no, C yes, G yes, A no. Two of four letters, so the share is 0.5.

A **unit test** is a piece of program that runs one small part of your program, mostly one function, and compares the result with an answer that is known from elsewhere. If the two differ, it says so. The small run above, written down as a program, is one.

Go has a place for such tests. Put the function into `main.go` in a folder `control`, as you are used to. Then make a second file beside it, `main_test.go`:

```go file=examples/F6/c06control/main_test.go region=test
package main

import "testing"

// The enzyme Taq I cuts DNA at TCGA: half of it is G or C.
func TestGCFraction(t *testing.T) {
    got, err := gcFraction("TCGA")
    if err != nil {
        t.Fatalf("gcFraction(TCGA) gives an error: %v", err)
    }
    if got != 0.5 {
        t.Errorf("gcFraction(TCGA) = %g; want 0.5", got)
    }
}
```

Read it line by line.

| Line | What it is for |
| --- | --- |
| `package main` | The file belongs to the same program, so the test may use `gcFraction`. |
| `import "testing"` | A kit that comes with Go, like `fmt`. |
| `func TestGCFraction(t *testing.T)` | A test is a function. Its name begins with `Test`, and it gets one value, `t`. |
| `t.Fatalf` | Writes a message and ends this test, because without a result there is nothing left to compare. |
| `t.Errorf` | Writes a message, marks the test as failed, and goes on. |

The star in `*testing.T` is the sign of a pointer from Chapter 5: the test writes its result into a record that the machine keeps, and not into a copy. Both tools write as `fmt.Printf` does, with `%g` for a number in its short form and `%v` for any value, here the error.

The end of the file name counts too. Files that end in `_test.go` are left out when you run the program, and they are used when you give this command:

```text file=examples/F6/c06control/session.txt region=pass
$ go test
PASS
ok      control 0.068s
```

PASS means that no test complained. The second line names the program and says how long the test took. You called nothing: `go test` looks for each function whose name begins with `Test` and runs it.

## See it fail once

A smoke alarm that has never made a sound may be a good one with no fire, or an empty box. So press the button. Go to the function and plant a fault. In place of `count++`, write `count = 1`. The box is then filled with 1 again and again and never counts further. Predict what the test will say.

```text file=examples/F6/c06control/session.txt region=fail
$ go test
--- FAIL: TestGCFraction (0.00s)
    main_test.go:13: gcFraction(TCGA) = 0.25; want 0.5
FAIL
exit status 1
FAIL    control 0.184s
```

The message has the same parts as the letters of the compiler in Chapter 1: a file, a line, and a reason. The reason is the sentence that you wrote in `t.Errorf`. It says what you called, what you got, and what you wanted.

Put `count++` back, run the test again, and see PASS. Now you know two things: the function gives the right answer here, and the test can tell the difference.

::: check chk:f6-06-errorf-or-fatalf
In the test above, someone changes `t.Fatalf` to `t.Errorf`. The function gives an error for TCGA. How many messages do you expect, and why?
:::
