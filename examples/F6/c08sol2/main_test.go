package main

import (
	"os"
	"path/filepath"
	"testing"
)

func TestReadMany(t *testing.T) {
	write := func(text string) string {
		file := filepath.Join(t.TempDir(), "a.fasta")
		if err := os.WriteFile(file, []byte(text), 0o644); err != nil {
			t.Fatal(err)
		}
		return file
	}
	all, err := readMany(write(">one\nATG\nCA\n>two\nGG\n"))
	if err != nil || len(all) != 2 || all[0].letters != "ATGCA" || all[1].letters != "GG" || all[1].name != "two" {
		t.Errorf("got %v, %v", all, err)
	}
	if _, err := readMany(write("ATG\n")); err == nil {
		t.Error("letters without a name gave no error")
	}
}
