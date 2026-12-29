// Command meselson copies DNA in heavy and then in light food, in three rival
// ways, and shows which bands stand in the tube after each round. It is the
// simulation of G2, Chapter 3.
//
//	go run ./G2/meselson -out G2/meselson/out
//
// A helix is two strands, and a strand is a row of 100 pieces. Each piece is
// heavy or light. New pieces are as heavy as the food of the round. The three
// models differ in the place of the old pieces:
//
//   - semiconservative: the two old strands part, and each gets a new partner;
//   - conservative: the old helix stays whole, and the other helix is new;
//   - dispersive: the strands are cut and joined again between all pieces, and
//     chance decides for each piece which of the two helices gets which old one.
//
// The letters of -medium are the food of each round, H for heavy and L for
// light. Only the dispersive model uses chance.
//
// It prints the result. With -out it also writes result.txt, bands.csv and
// summary.json.
package main

import (
	"errors"
	"flag"
	"fmt"
	"io"
	"os"
	"strings"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "meselson:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("meselson", flag.ContinueOnError)
	flags.SetOutput(screen)
	start := flags.String("start", "heavy", "the DNA at the start: heavy or light")
	medium := flags.String("medium", "HHLLLL", "the food of each round, H for heavy and L for light, 1 to 12 letters")
	helices := flags.Int("helices", 1, "the number of helices at the start, 1 to 100")
	pieces := flags.Int("pieces", 100, "the number of pieces in a strand, 1 to 1000")
	seed := flags.Uint64("seed", 20270101, "the seed of the random numbers, which only the dispersive model uses")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	food := strings.ToUpper(*medium)
	if *start != "heavy" && *start != "light" {
		return errors.New("-start must be heavy or light")
	}
	if len(food) < 1 || len(food) > 12 || strings.Trim(food, "HL") != "" {
		return errors.New("-medium must be 1 to 12 letters, each H or L")
	}
	if *helices < 1 || *helices > 100 || *pieces < 1 || *pieces > 1000 {
		return errors.New("-helices must be from 1 to 100, and -pieces from 1 to 1000")
	}
	if *helices**pieces<<len(food) > 50_000_000 {
		return errors.New("this run is too large: take fewer rounds, helices or pieces")
	}

	found := study(setup{*start == "heavy", food, *helices, *pieces, *seed})
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./G2/meselson -start %s -medium %s -helices %d -pieces %d -seed %d -out G2/meselson/out",
		*start, food, *helices, *pieces, *seed)
	return found.save(*out, command)
}
