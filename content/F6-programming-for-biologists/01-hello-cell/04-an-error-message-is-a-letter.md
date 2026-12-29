---
title: An error message is a letter
---

You write names on four petri dishes, and on one lid you write `Sacharomyces`, with one c too few. A colleague reads the lid, sees yeast, and goes on. People read through small mistakes all day and hardly notice them. The machine does not. For Go, a name with one letter missing is another name, and nothing has this name.

Leave out one letter on purpose, so that `Println` becomes `Printn`:

```go file=examples/F6/c01hellocell/testdata/printn.go region=fault
fmt.Printn("Hello, cell")
```

```text file=examples/F6/c01hellocell/session.txt region=error-printn
$ go run .
# hellocell
./main.go:6:6: undefined: fmt.Printn
```

Many people feel a small shock at such a line, as if the machine had shouted. Read it slowly, and it is a short letter. It says where to look and what could not be understood. It does not say that you are bad at this. @fig:f6-01-error-letter puts it in an envelope.

::: figure fig:f6-01-error-letter {fig=f6-01-error-letter width=1 alt="A large envelope that carries the message ./main.go:6:6: undefined: fmt.Printn like an address. Four short lines lead from the parts of the message to words. main.go is the file. The first 6 is the line. The second 6 is the sign in the line. The rest, undefined: fmt.Printn, is what the machine could not accept. In the left corner stand the words from the compiler, to you. A stamp in the right corner shows a budding yeast cell."}
The message is an address and one sentence. The address leads you to a line of your own file and to a sign in that line.
:::

Here is the message part by part, in the order of the envelope:

- `# hellocell` is the name of the program. The letters about it follow.
- `./main.go` is the file. The dot and the slash mean "in this folder".
- `6` is the line, counted from 1 at the top.
- `6` again is the place in that line. Count the Tab at the start as one sign, then `f`, `m`, `t` and the point: the sixth sign is the `P` of `Printn`.
- `undefined: fmt.Printn` is the reason. "Undefined" means that nothing has this name. The kit `fmt` has no tool `Printn`.

So you go to line 6, look at the word that the letter names, and put the l back. Run again. That is the whole repair.

## When the finger points beside the fault

Now forget the second quotation mark. Your prediction from the start of the chapter is about to be tested.

```go file=examples/F6/c01hellocell/testdata/quote.go.txt region=fault
fmt.Println("Hello, cell)
```

```text file=examples/F6/c01hellocell/session.txt region=error-quote
$ go run .
# hellocell
./main.go:6:27: newline in string
./main.go:6:27: syntax error: unexpected newline in argument list; possibly missing comma or )
```

The machine ran nothing, not even a part. This time the letter has two lines, and both point to sign 27 of line 6, which is the end of the line. Why the end? The first quotation mark says "text begins here". Everything after it is text, also the bracket. The machine takes sign after sign and waits for the mark that ends the text, and the line ends first. "Newline in string" says it in three words: a line ended (a newline) inside a text (a string).

So the place in the message is the place where the machine could not go on. The mistake is often there, and sometimes a little before it. When line 6 looks right to you, look back along the line, and then at the line above.

The second line came from the same mistake. One missing sign can bring three or four complaints, so start with the first message, repair it, and run again. The others may be gone.

::: check chk:f6-01-read-address
A message begins with `./main.go:12:9:`. Which file do you open, and to which line and sign do you go?
:::

::: check chk:f6-01-find-import
You type `hellocell` again from memory, and the machine answers `./main.go:4:2: undefined: fmt`. Look at the program that it read, below. What is missing?

```go file=examples/F6/c01hellocell/testdata/noimport.go region=program
package main

func main() {
    fmt.Println("Hello, cell")
}
```
:::

## Messages that are not about your text

A few letters are about the place where you stand and not about the program. If you forget `go mod init`, or if you type `go run .` in the wrong folder, the message says `go.mod file not found`. Look at the folder first: on most computers the terminal shows its name beside the place where you type. Then go to the right folder with `cd`, or make the file with `go mod init`.

When a message makes no sense to you, copy its last part, without the name of your file, into a search engine. Someone has had the same letter before you. This is not cheating. It is how people work who do this each day.

## A tidy text is easier to repair

One more tool belongs here. This program runs, but the eye trips over it:

```go file=examples/F6/c01hellocell/testdata/untidy.go.txt region=program
package main
import "fmt"
func main() {
fmt.Println("Hello, cell")
      fmt.Println( "Hello, bud" )
}
```

Go comes with a tool that sets each line at its place. It changes the layout and not what the program does:

```text file=examples/F6/c01hellocell/session.txt region=tidy
$ gofmt -w main.go
$ cat main.go
package main

import "fmt"

func main() {
    fmt.Println("Hello, cell")
    fmt.Println("Hello, bud")
}
```

The first command, `gofmt -w main.go`, writes the tidy text back into the file and prints nothing. In the terminal, silence is a good sign. The second command, `cat main.go`, shows the file. (In the Command Prompt of Windows the word is `type`.) Because everyone uses the same tool, all Go programs look alike, and you can read a program by a stranger as easily as your own.
