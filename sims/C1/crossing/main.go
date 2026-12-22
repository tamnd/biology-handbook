// Command crossing finds how long a molecule needs to cross a cell of each size
// by diffusion alone, and compares the result with the law t = L*L/(2nD). It is
// the simulation of C1, Chapter 2.
//
//	go run ./C1/crossing -out C1/crossing/out
//
// It writes law.csv (the number of steps against the distance, in 1, 2 and 3
// dimensions), cells.csv (the time in seconds for each cell and molecule),
// msd.csv (the mean square displacement against the number of steps) and
// summary.json. With no -out it prints the table of the cells.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math/rand/v2"
	"os"
	"path/filepath"
	"strconv"

	"github.com/tamnd/biology-handbook/sims/lib/walk"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "crossing:", err)
		os.Exit(1)
	}
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("crossing", flag.ContinueOnError)
	fs.SetOutput(w)
	seed := fs.Uint64("seed", 20270101, "the seed of the random numbers")
	walkers := fs.Int("walkers", 4000, "the number of molecules for each point")
	r := fs.Int("r", 40, "the number of steps from the start to the end of the crossing in cells.csv")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the cells")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *walkers < 100 || *r < 2 || *r > 200 {
		return errors.New("-walkers must be at least 100, and -r from 2 to 200")
	}
	rng := rand.New(rand.NewPCG(*seed, 1))

	line, ball := measure(rng, 1, *r, *walkers), measure(rng, 3, *r, *walkers)
	rows := table(line, ball)
	cellRows := [][]string{{"cell", "size_um", "molecule", "medium", "D_um2_per_s",
		"wall_to_wall_law_s", "wall_to_wall_sim_s", "wall_to_wall_se_s",
		"centre_to_surface_law_s", "centre_to_surface_sim_s", "centre_to_surface_se_s"}}
	for _, c := range rows {
		cellRows = append(cellRows, []string{c.Cell.Name, num(c.Size), c.Molecule.Name, c.Medium, num(c.D),
			num(c.Wall), num(c.WallSim), num(c.WallSE), num(c.Centre), num(c.CentreSim), num(c.CentreSE)})
	}
	if *out == "" {
		cw := csv.NewWriter(w)
		return cw.WriteAll(cellRows)
	}

	lawRows := [][]string{{"dim", "r_steps", "mean_steps", "se_steps", "mean_square_at_end", "ratio", "se_ratio",
		"median_steps", "slowest_5_per_cent_steps"}}
	slopes := map[string]float64{}
	for dim := 1; dim <= 3; dim++ {
		var scales []Scale
		for _, r := range []int{4, 8, 16, 32, 64} {
			s := measure(rng, dim, r, *walkers)
			scales = append(scales, s)
			lawRows = append(lawRows, []string{strconv.Itoa(dim), strconv.Itoa(r), num(s.Steps), num(s.StepsSE),
				num(s.Square), num(s.Ratio()), num(s.RatioSE()), num(s.Median), num(s.Slowest5)})
		}
		slopes[fmt.Sprintf("%dd", dim)] = short(slope(scales))
	}

	const msdSteps = 200
	msdRows := [][]string{{"steps", "msd_1d", "msd_2d", "msd_3d", "law"}}
	var msd [4][]float64
	for dim := 1; dim <= 3; dim++ {
		msd[dim] = walk.MeanSquare(rng, dim, msdSteps, *walkers)
	}
	for s := 0; s <= msdSteps; s += 5 {
		msdRows = append(msdRows, []string{strconv.Itoa(s), num(msd[1][s]), num(msd[2][s]), num(msd[3][s]), strconv.Itoa(s)})
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	command := fmt.Sprintf("# go run ./C1/crossing -seed %d -walkers %d -r %d -out C1/crossing/out\n", *seed, *walkers, *r)
	for name, rows := range map[string][][]string{"law.csv": lawRows, "cells.csv": cellRows, "msd.csv": msdRows} {
		if err := writeCSV(filepath.Join(*out, name), command, rows); err != nil {
			return err
		}
	}
	summary, err := json.MarshalIndent(map[string]any{
		"seed": *seed, "walkers": *walkers, "r_steps": *r,
		"ratio_wall_to_wall": short(line.Ratio()), "ratio_wall_to_wall_se": short(line.RatioSE()),
		"ratio_centre_to_surface": short(ball.Ratio()), "ratio_centre_to_surface_se": short(ball.RatioSE()),
		"slope_of_log_steps": slopes,
		// The two cells of the text: a protein with D = 10 µm²/s from the
		// centre to the surface, by the law.
		"centre_to_surface_radius_5_um_D_10_s":   short(walk.CrossTime(3, 5, 10)),
		"centre_to_surface_radius_500_um_D_10_s": short(walk.CrossTime(3, 500, 10)),
	}, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(filepath.Join(*out, "summary.json"), append(summary, '\n'), 0o644)
}

// num writes a number with four significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 4, 64) }

// short rounds a number to four significant digits. The digits after these can
// differ from one kind of computer to another.
func short(x float64) float64 {
	y, _ := strconv.ParseFloat(num(x), 64)
	return y
}

func writeCSV(path, comment string, rows [][]string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	if _, err := f.WriteString(comment); err != nil {
		return err
	}
	if err := csv.NewWriter(f).WriteAll(rows); err != nil {
		return err
	}
	return f.Close()
}
