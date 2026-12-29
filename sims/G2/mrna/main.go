// Command mrna follows the copies of one message in many cells, one copy at a
// time. It is a simulation of G2, Chapter 10.
//
//	go run ./G2/mrna -out G2/mrna/out
//
// A gene opens at the time 0. New copies then come at random, with a constant
// mean number in a minute, s. Each copy has the same chance to be destroyed in
// the next moment, whether it is old or new; the decay constant is k. Later the
// gene closes, and the copies that are left are destroyed one by one. The
// program counts the copies in each cell and compares the mean with the formula
//
//	m(t) = s/k (1 - exp(-k t)) while the gene is open,
//
// with the steady level s/k and the half-life ln 2/k. The events come from the
// package lib/ssa. The default numbers are made up and of a common size.
//
// It prints the result. With -out it also writes result.txt, course.csv,
// copies.csv and summary.json.
package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "mrna:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("mrna", flag.ContinueOnError)
	flags.SetOutput(screen)
	synthesis := flags.Float64("synthesis", 1.73, "the mean number of new copies in a minute while the gene is open, above 0")
	halflife := flags.Float64("halflife", 2, "the half-life of a copy in minutes, above 0")
	closes := flags.Int("close", 30, "the minute at which the gene closes")
	end := flags.Int("end", 50, "the last minute of the table, later than -close and at most 1000")
	cells := flags.Int("cells", 5000, "the number of cells, 100 to 1000000")
	seed := flags.Uint64("seed", 20270101, "the seed of the random numbers")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	if !(*synthesis > 0) || !(*halflife > 0) || math.IsInf(*synthesis, 0) || math.IsInf(*halflife, 0) {
		return errors.New("-synthesis and -halflife must be above 0")
	}
	if *closes < 1 || *end <= *closes || *end > 1000 || *cells < 100 || *cells > 1_000_000 {
		return errors.New("-close must be 1 or more, -end later and at most 1000, and -cells from 100 to 1000000")
	}
	if *synthesis*float64(*closes)*float64(*cells) > 5e7 {
		return errors.New("this run is too large: take a lower -synthesis, fewer cells or an earlier -close")
	}

	s := setup{*synthesis, math.Ln2 / *halflife, *closes, *end, *cells, *seed}
	found := study(s)
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./G2/mrna -synthesis %g -halflife %g -close %d -end %d -cells %d -seed %d -out G2/mrna/out",
		*synthesis, *halflife, *closes, *end, *cells, *seed)
	return found.save(*out, command)
}
