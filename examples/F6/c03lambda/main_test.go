package main

import (
	"os"
	"strings"
	"testing"
)

func Example() {
	main()
	// Output:
	// 24 of 48 letters, 50.0 percent
}

// The letters in the program are the first 48 of the record.
func TestLettersOfTheRecord(t *testing.T) {
	path := "../../../data/F6/lambda-genome/extract/lambda.fasta"
	record, err := os.ReadFile(path)
	if err != nil {
		t.Fatal(err)
	}
	source, err := os.ReadFile("main.go")
	if err != nil {
		t.Fatal(err)
	}
	first := strings.Split(string(record), "\n")[1][:48]
	if !strings.Contains(string(source), `"`+first+`"`) {
		t.Errorf("main.go does not hold %s", first)
	}
}
