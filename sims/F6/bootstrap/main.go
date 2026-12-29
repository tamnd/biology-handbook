// Command bootstrap draws new samples from a sample and shows how far the mean
// moves. It is the simulation of F6, Chapter 11.
//
//	go run ./F6/bootstrap -out F6/bootstrap/out
//
// The sample is the body mass of ten gentoo penguins in g, or values of your
// own. One resample draws as many values as the sample has, each time from all
// the values, so a value can come twice or not at all. The variance of the mean
// of a resample is known without dice: it is s²/n, where n is the number of
// values and s² their variance with the divisor n.
//
// With -what median or -what largest the program follows another number. The
// largest value shows a case in which the bootstrap fails.
//
// It prints the result. With -out it also writes result.txt, resamples.csv,
// bars.csv and summary.json.
package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"strconv"
	"strings"
)

// The masses in g of the ten gentoo penguins of Chapter 11, from the table
// data/F6/penguins.
const tenPenguins = "4700,5250,5800,5300,5300,4200,5550,4650,4600,4400"

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "bootstrap:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("bootstrap", flag.ContinueOnError)
	flags.SetOutput(screen)
	list := flags.String("values", tenPenguins, "the sample, with commas between the values")
	file := flags.String("file", "", "a text file with the sample, one value on each line; it replaces -values")
	what := flags.String("what", "mean", "what to work out for each resample: mean, median or largest")
	rounds := flags.Int("rounds", 10000, "the number of resamples")
	seed := flags.Uint64("seed", 20270101, "the seed of the random numbers")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	if *rounds < 100 || *rounds > 1000000 {
		return errors.New("-rounds must be from 100 to 1000000")
	}
	pieces := strings.Split(*list, ",")
	source := fmt.Sprintf("-values %s", *list)
	if *file != "" {
		data, err := os.ReadFile(*file)
		if err != nil {
			return err
		}
		pieces = strings.Fields(string(data)) // cuts at spaces and at the ends of lines
		source = fmt.Sprintf("-file %q", *file)
	}
	sample, err := readValues(pieces)
	if err != nil {
		return err
	}

	found, err := study(sample, *what, *rounds, *seed)
	if err != nil {
		return err
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./F6/bootstrap %s -what %s -rounds %d -seed %d -out F6/bootstrap/out", source, *what, *rounds, *seed)
	return found.save(*out, command)
}

// readValues turns pieces of text into numbers.
func readValues(pieces []string) ([]float64, error) {
	var values []float64
	for _, piece := range pieces {
		value, err := strconv.ParseFloat(strings.TrimSpace(piece), 64)
		// value-value is 0 for each number that has a size, and not for NaN and Inf.
		if err != nil || value-value != 0 {
			return nil, fmt.Errorf("%q is not a number", piece)
		}
		values = append(values, value)
	}
	if len(values) < 2 {
		return nil, errors.New("the sample needs 2 values or more")
	}
	return values, nil
}
