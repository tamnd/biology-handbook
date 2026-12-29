// Command lac prints how strongly the lac genes of E. coli are read, for many
// genotypes and foods. It is a simulation of G2, Chapter 10.
//
//	go run ./G2/lac -out G2/lac/out
//	go run ./G2/lac -genes "I- O+ Z+ / I+ O+ Z-"
//
// The program has no chance and no rates in it. It follows rules: who is there,
// what holds what, and what is then read. A partial diploid has two pieces of
// DNA with lac genes. A protein made from one piece can reach the other one. An
// operator or a promoter works only for the genes on its own piece. The program
// comes to each answer by these rules. No answer is stored in it.
//
// It prints the result. With -out it also writes result.txt, table.csv and
// summary.json.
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
		fmt.Fprintln(os.Stderr, "lac:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("lac", flag.ContinueOnError)
	flags.SetOutput(screen)
	genes := flags.String("genes", "", "one genotype, such as \"I- O+ Z+ / I+ O+ Z-\", with the reason for each answer; without it the program prints its table")
	glucose := flags.String("glucose", "both", "what glucose does: door (it keeps lactose out), cap (it takes away the help of CAP) or both")
	show := flags.String("show", "lacZ", "what the table shows: lacZ, lacY or message")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}
	if *glucose != "door" && *glucose != "cap" && *glucose != "both" {
		return errors.New("-glucose must be door, cap or both")
	}
	if *show != "lacZ" && *show != "lacY" && *show != "message" {
		return errors.New("-show must be lacZ, lacY or message")
	}

	rules := effects{door: *glucose != "cap", helper: *glucose != "door"}
	command := fmt.Sprintf("go run ./G2/lac -glucose %s -show %s", *glucose, *show)
	var found result
	if *genes == "" {
		found = table(rules, *show)
	} else {
		g, err := parse(*genes)
		if err != nil {
			return err
		}
		found = explain(g, rules, *show)
		command += fmt.Sprintf(" -genes %q", *genes)
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	return found.save(*out, command+" -out G2/lac/out")
}
