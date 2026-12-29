// Command grid runs the Game of Life, a world of squares with one rule for each
// square. It is a simulation of F6, Chapter 12.
//
//	go run ./F6/grid -out F6/grid/out
//
// Each square has up to eight neighbours. A living square lives on with 2 or 3
// living neighbours, and an empty square comes to life with 3. All others are
// empty in the next step. All squares take the step at the same time, so the
// program reads the old grid and writes a new one. Outside the grid nothing
// lives.
//
// The world starts with a glider: five living squares that have the same shape
// again after 4 steps, one row and one column farther. With -in-place the
// program makes a fault on purpose. It writes into the grid that it still reads.
//
// It prints the result. With -out it also writes result.txt, cells.csv,
// counts.csv and summary.json.
package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "grid:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("grid", flag.ContinueOnError)
	flags.SetOutput(screen)
	var s settings
	flags.StringVar(&s.start, "start", "glider", "the world at the start: glider, blinker, block or random")
	flags.IntVar(&s.rows, "rows", 8, "the number of rows")
	flags.IntVar(&s.columns, "columns", 8, "the number of columns")
	flags.IntVar(&s.steps, "steps", 4, "the number of steps")
	flags.BoolVar(&s.inPlace, "in-place", false, "show the fault: change the grid while the program still reads it")
	flags.IntVar(&s.share, "share", 30, "with -start random: how many squares of 100 live at the start")
	flags.Uint64Var(&s.seed, "seed", 20270101, "with -start random: the seed of the random numbers")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	switch {
	case s.rows < 5 || s.rows > 200 || s.columns < 5 || s.columns > 200:
		return errors.New("-rows and -columns must be from 5 to 200")
	case s.steps < 1 || s.steps > 1000:
		return errors.New("-steps must be from 1 to 1000")
	case s.share < 0 || s.share > 100:
		return errors.New("-share must be from 0 to 100")
	}

	found, err := study(s)
	if err != nil {
		return err
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./F6/grid -start %s -rows %d -columns %d -steps %d -in-place=%t -share %d -seed %d -out F6/grid/out",
		s.start, s.rows, s.columns, s.steps, s.inPlace, s.share, s.seed)
	return found.save(*out, command)
}
