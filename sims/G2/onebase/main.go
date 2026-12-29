// Command onebase makes each change of one base in the genetic code and in a
// gene, and counts how many are silent, missense and nonsense. It is the
// simulation of G2, Chapter 9.
//
//	go run ./G2/onebase -out G2/onebase/out
//
// First it counts all 549 changes of one base in the 61 codons for amino acids.
// This count is exact. Then it does the same for all the places of one gene.
// At the end it changes the gene at random, one base at a time, always from the
// healthy gene, and compares the shares with the exact count.
//
// The gene is the coding sequence of human beta-globin (hbb.fasta, from
// Ensembl), or a FASTA file of your own. With -change 20T the program also says
// what one change does.
//
// It prints the result. With -out it also writes result.txt, code.csv,
// classes.csv, random.csv and summary.json.
package main

import (
	_ "embed" // puts the file hbb.fasta into the program
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
)

//go:embed hbb.fasta
var globin string

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "onebase:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("onebase", flag.ContinueOnError)
	flags.SetOutput(screen)
	file := flags.String("file", "", "a FASTA file with a coding sequence from start to stop; with none, the program takes human beta-globin")
	changes := flags.Int("changes", 10000, "the number of random changes, 100 to 10000000")
	transition := flags.Float64("transition", 1, "how many times as likely A<->G and C<->T are as each other change, 0 to 1000")
	seed := flags.Uint64("seed", 20270101, "the seed of the random numbers")
	change := flags.String("change", "", "one change to look at: 20T puts a T at base 20 of the gene")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	if *changes < 100 || *changes > 10_000_000 {
		return errors.New("-changes must be from 100 to 10000000")
	}
	if !(*transition >= 0 && *transition <= 1000) {
		return errors.New("-transition must be from 0 to 1000")
	}

	fasta := globin
	if *file != "" {
		data, err := os.ReadFile(*file)
		if err != nil {
			return err
		}
		fasta = string(data)
	}
	g, err := readGene(fasta)
	if err != nil {
		return err
	}
	found, err := study(g, *changes, *transition, *seed, *change)
	if err != nil {
		return err
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./G2/onebase -file %q -changes %d -transition %g -seed %d -change %q -out G2/onebase/out",
		*file, *changes, *transition, *seed, *change)
	return found.save(*out, command)
}
