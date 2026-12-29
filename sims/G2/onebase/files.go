package main

import (
	"encoding/csv"
	"encoding/json"
	"os"
	"path/filepath"
	"strconv"
)

// A result is all that one run of the program has found.
type result struct {
	text    string                // what the program prints
	tables  map[string][][]string // the name of a CSV file, and its rows
	summary map[string]any        // the main numbers
}

// save writes a result into a folder: result.txt, one CSV file for each table,
// and summary.json. The first line of each CSV file is the command of the run.
func (r result) save(folder, command string) error {
	if err := os.MkdirAll(folder, 0o755); err != nil {
		return err
	}
	if err := os.WriteFile(filepath.Join(folder, "result.txt"), []byte(r.text), 0o644); err != nil {
		return err
	}
	for name, rows := range r.tables {
		if err := saveTable(filepath.Join(folder, name), command, rows); err != nil {
			return err
		}
	}
	data, err := json.MarshalIndent(r.summary, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(folder, "summary.json"), append(data, '\n'), 0o644)
}

func saveTable(name, command string, rows [][]string) error {
	file, err := os.Create(name)
	if err != nil {
		return err
	}
	defer file.Close()
	if _, err := file.WriteString("# simulated: " + command + "\n"); err != nil {
		return err
	}
	if err := csv.NewWriter(file).WriteAll(rows); err != nil {
		return err
	}
	return file.Close()
}

// number writes a number with at most four digits that count.
func number(x float64) string { return strconv.FormatFloat(x, 'g', 4, 64) }

// short rounds a number to four digits that count. The later digits can differ
// from one kind of computer to another.
func short(x float64) float64 {
	y, _ := strconv.ParseFloat(number(x), 64)
	return y
}
