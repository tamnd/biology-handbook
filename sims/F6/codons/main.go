// Command codons reads a strand of DNA in groups of three letters and writes
// the protein. It is a simulation of F6, Chapter 8.
//
//	go run ./F6/codons -out F6/codons/out
//
// The strand is a gene of phage lambda with 201 letters, or a FASTA file of
// your own. The program reads both strands with a shift of 0, 1 and 2 letters.
// It prints the table of the 64 codons and says how often the gene uses each
// of them. With -change or -lose it changes one letter first and shows what
// this does to the protein. There is no chance in this program.
//
// It prints the result. With -out it also writes result.txt, codons.csv,
// readings.csv and summary.json.
package main

import (
	_ "embed" // puts the file cro.fasta into the program
	"flag"
	"fmt"
	"io"
	"os"
	"strings"

	"github.com/tamnd/biology-handbook/sims/lib/seq"
)

//go:embed cro.fasta
var croFasta string

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "codons:", err)
		os.Exit(1)
	}
}

func run(args []string, screen io.Writer) error {
	flags := flag.NewFlagSet("codons", flag.ContinueOnError)
	flags.SetOutput(screen)
	file := flags.String("file", "", "a FASTA file; with none, the program reads the gene cro of phage lambda")
	from := flags.Int("from", 1, "the first letter to read, counted from 1")
	letters := flags.Int("letters", 0, "how many letters to read; 0 means all")
	change := flags.String("change", "", "put another letter in one place: 12A puts an A at letter 12")
	lose := flags.Int("lose", 0, "take away the letter at this place, counted from 1; 0 means none")
	out := flags.String("out", "", "a folder for the files of the result")
	if err := flags.Parse(args); err != nil {
		return err
	}

	record, err := readStrand(*file)
	if err != nil {
		return err
	}
	before, err := cut(record.DNA, *from, *letters)
	if err != nil {
		return err
	}
	after := before
	if *change != "" {
		if after, err = changeLetter(after, *change); err != nil {
			return err
		}
		if after == before {
			return fmt.Errorf("-change %s changes nothing, because this letter is there already", *change)
		}
	}
	if *lose != 0 {
		if after, err = loseLetter(after, *lose); err != nil {
			return err
		}
	}

	found, err := study(record.Name, before, after)
	if err != nil {
		return err
	}
	if _, err := io.WriteString(screen, found.text); err != nil || *out == "" {
		return err
	}
	command := fmt.Sprintf("go run ./F6/codons -file %q -from %d -letters %d -change %q -lose %d -out F6/codons/out",
		*file, *from, *letters, *change, *lose)
	return found.save(*out, command)
}

// readStrand reads the first sequence of a FASTA file. With no name of a file it
// takes the gene that is built into the program.
func readStrand(name string) (seq.Record, error) {
	var source io.Reader = strings.NewReader(croFasta)
	if name != "" {
		file, err := os.Open(name)
		if err != nil {
			return seq.Record{}, err
		}
		defer file.Close()
		source = file
	}
	records, err := seq.ReadFasta(source)
	if err != nil {
		return seq.Record{}, err
	}
	return records[0], nil
}
