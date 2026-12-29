// Command drift follows each copy of a gene on an island as an agent of its own.
// It is a simulation of F6, Chapter 12.
//
//	go run ./F6/drift -out F6/drift/out
//
// An island has 16 copies of a gene. Four of them are a variant that makes no
// difference to its owner. Each copy knows from which copy of the start it
// comes: its founder. To make the next generation, each new copy takes one old
// copy at random and becomes like it. This goes on until all copies have the
// same founder. The program first prints one island and then counts the ends of
// 10,000 islands.
//
// It prints the result. With -out it also writes result.txt, island.csv,
// means.csv, founders.csv and summary.json.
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
		fmt.Fprintln(os.Stderr, "drift:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("drift", flag.ContinueOnError)
	flags.SetOutput(screen)
	copies := flags.Int("copies", 16, "the number of copies of the gene on an island")
	variants := flags.Int("variants", 4, "how many of the copies are the variant at the start")
	islands := flags.Int("islands", 10000, "the number of islands")
	seed := flags.Uint64("seed", 20270101, "the seed of the random numbers")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	switch {
	case *copies < 2 || *copies > 200:
		return errors.New("-copies must be from 2 to 200")
	case *variants < 0 || *variants > *copies:
		return errors.New("-variants must be from 0 to the number of copies")
	case *islands < 1 || *islands > 100000:
		return errors.New("-islands must be from 1 to 100000")
	}

	found := study(*copies, *variants, *islands, *seed)
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./F6/drift -copies %d -variants %d -islands %d -seed %d -out F6/drift/out", *copies, *variants, *islands, *seed)
	return found.save(*out, command)
}
