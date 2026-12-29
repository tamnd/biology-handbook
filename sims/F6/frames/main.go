// Command frames looks for open frames in DNA that chance has written. It is a
// simulation of F6, Chapter 8.
//
//	go run ./F6/frames -out F6/frames/out
//
// First it starts at a random place and reads codons until the first stop, many
// times. With equal bases 3 of the 64 codons are stops, so the mean number of
// codons up to and with the stop is 64/3 = 21.3. Then it makes random strands
// as long as the genome of phage lambda. In each one it counts the open frames,
// from ATG to the next stop, in all six ways to read the two strands.
//
// It prints the result. With -out it also writes result.txt, stops.csv,
// frames.csv and summary.json.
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
		fmt.Fprintln(os.Stderr, "frames:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("frames", flag.ContinueOnError)
	flags.SetOutput(screen)
	var s settings
	flags.IntVar(&s.gc, "gc", 50, "how many letters of 100 are G or C")
	flags.IntVar(&s.readings, "readings", 10000, "how often to read up to the first stop")
	flags.IntVar(&s.letters, "letters", 48502, "the length of a random strand; 48502 is the length of lambda")
	flags.IntVar(&s.strands, "strands", 100, "how many random strands to search")
	flags.Uint64Var(&s.seed, "seed", 20270101, "the seed of the random numbers")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	switch {
	case s.gc < 10 || s.gc > 90:
		return errors.New("-gc must be from 10 to 90")
	case s.readings < 1 || s.readings > 1000000:
		return errors.New("-readings must be from 1 to 1000000")
	case s.letters < 5 || s.letters > 1000000:
		return errors.New("-letters must be from 5 to 1000000")
	case s.strands < 1 || s.strands > 10000:
		return errors.New("-strands must be from 1 to 10000")
	}

	found, err := study(s)
	if err != nil {
		return err
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./F6/frames -gc %d -readings %d -letters %d -strands %d -seed %d -out F6/frames/out",
		s.gc, s.readings, s.letters, s.strands, s.seed)
	return found.save(*out, command)
}
