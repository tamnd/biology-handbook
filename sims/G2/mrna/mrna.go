package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"slices"
	"strconv"
	"strings"

	"github.com/tamnd/biology-handbook/sims/lib/ssa"
)

// A setup is what the flags say. Times are in minutes.
type setup struct {
	synthesis   float64 // new copies in a minute while the gene is open
	decay       float64 // the decay constant k
	closes, end int
	cells       int
	seed        uint64
}

// level gives the mean number of copies by the formula. The gene opens at 0,
// with no copy in the cell.
func (s setup) level(t float64) float64 {
	steady, closes := s.synthesis/s.decay, float64(s.closes)
	if t <= closes {
		return steady * (1 - math.Exp(-s.decay*t))
	}
	return s.level(closes) * math.Exp(-s.decay*(t-closes))
}

// A cell is what happened in one cell.
type cell struct {
	copies []int     // the number of copies at each whole minute
	ages   []float64 // the age of each copy when it was destroyed
	losses []float64 // the times at which a copy was destroyed after the gene closed
}

// live runs one cell until the gene is closed and all its copies are gone.
func live(s setup, rng *rand.Rand) cell {
	c := cell{copies: make([]int, s.end+1)}
	var births []float64 // when each copy that is there now was made
	minute := 0          // the next minute to write down

	// see comes after each event, with the time and the new number of copies.
	see := func(t float64, n []int) {
		for ; minute <= s.end && float64(minute) < t; minute++ {
			c.copies[minute] = len(births)
		}
		if n[0] > len(births) {
			births = append(births, t)
		}
		if n[0] < len(births) {
			// All copies have the same chance, so take any one of them.
			i := rng.IntN(len(births))
			c.ages = append(c.ages, t-births[i])
			if t > float64(s.closes) {
				c.losses = append(c.losses, t-float64(s.closes))
			}
			births[i] = births[len(births)-1]
			births = births[:len(births)-1]
		}
	}
	made := ssa.Reaction{Rate: func([]int) float64 { return s.synthesis }, Change: []int{1}}
	destroyed := ssa.Reaction{Rate: func(n []int) float64 { return s.decay * float64(n[0]) }, Change: []int{-1}}

	n := ssa.Run(rng, []int{0}, []ssa.Reaction{made, destroyed}, float64(s.closes), see)
	shift := float64(s.closes) // the second run counts its time from the closing
	ssa.Run(rng, n, []ssa.Reaction{destroyed}, math.Inf(1), func(t float64, n []int) { see(shift+t, n) })
	return c
}

// An outcome holds the numbers of all cells together.
type outcome struct {
	mean, variance, empty []float64 // for each minute; empty is the share of cells with no copy
	one                   []int     // the copies in the first cell
	ages                  []float64 // sorted
	halfGone              float64   // the time after the closing until half of the copies are gone
	atClosing             int       // the copies in all cells when the gene closes
	copies                []int     // how many cells have 0, 1, 2 and more copies when the gene closes
}

func simulate(s setup) outcome {
	rng := rand.New(rand.NewPCG(s.seed, 1))
	o := outcome{mean: make([]float64, s.end+1), variance: make([]float64, s.end+1), empty: make([]float64, s.end+1)}
	each := 1 / float64(s.cells)
	var losses []float64
	for i := range s.cells {
		c := live(s, rng)
		if i == 0 {
			o.one = c.copies
		}
		for t, n := range c.copies {
			o.mean[t] += float64(n) * each
			o.variance[t] += float64(n) * float64(n) * each
			if n == 0 {
				o.empty[t] += each
			}
		}
		o.ages = append(o.ages, c.ages...)
		losses = append(losses, c.losses...)
		n := c.copies[s.closes]
		for len(o.copies) <= n {
			o.copies = append(o.copies, 0)
		}
		o.copies[n]++
	}
	for t := range o.variance {
		o.variance[t] -= o.mean[t] * o.mean[t]
	}
	slices.Sort(o.ages)
	slices.Sort(losses)
	o.atClosing = len(losses)
	o.halfGone = middle(losses)
	return o
}

// middle gives the value in the middle of a sorted list.
func middle(sorted []float64) float64 {
	if len(sorted) == 0 {
		return math.NaN()
	}
	return sorted[(len(sorted)-1)/2]
}

func average(values []float64) float64 {
	sum := 0.0
	for _, x := range values {
		sum += x
	}
	return sum / float64(len(values))
}

// study runs the cells and writes the text and the tables.
func study(s setup) result {
	o := simulate(s)
	var text strings.Builder
	fmt.Fprintf(&text, "%d cells. The gene opens at minute 0 and closes at minute %d (seed %d).\n", s.cells, s.closes, s.seed)
	fmt.Fprintf(&text, "Synthesis s = %.4g copies in a minute, decay constant k = %.4g in a minute.\n\n", s.synthesis, s.decay)

	fmt.Fprintln(&text, "minute  gene    mean of cells  formula  variance  cells with no copy  copies in cell 1")
	rows := [][]string{{"minute", "gene", "mean", "formula", "variance", "share_with_no_copy", "cell_1"}}
	step := max(s.end/25, 1)
	for t := range s.end + 1 {
		gene := "open"
		if t >= s.closes {
			gene = "closed"
		}
		formula := s.level(float64(t))
		if t%step == 0 {
			fmt.Fprintf(&text, "%6d  %-6s  %13.3f  %7.3f  %8.3f  %17.1f%%  %16d\n", t, gene, o.mean[t], formula, o.variance[t], 100*o.empty[t], o.one[t])
		}
		rows = append(rows, []string{strconv.Itoa(t), gene, number(o.mean[t]), number(formula), number(o.variance[t]), number(o.empty[t]), strconv.Itoa(o.one[t])})
	}

	steady, halflife := s.synthesis/s.decay, math.Ln2/s.decay
	fmt.Fprintln(&text, "\n                                              cells   law")
	fmt.Fprintf(&text, "copies in a cell when the gene closes       %7.3f   %.3f = s/k (1 - exp(-k t)), and s/k = %.3f\n", o.mean[s.closes], s.level(float64(s.closes)), steady)
	fmt.Fprintf(&text, "minutes until half of these copies are gone %7.3f   %.3f = ln 2/k\n", o.halfGone, halflife)
	fmt.Fprintf(&text, "mean age of a copy when it is destroyed     %7.3f   %.3f = 1/k\n", average(o.ages), 1/s.decay)
	fmt.Fprintf(&text, "half of the copies die before the age       %7.3f   %.3f = ln 2/k\n", middle(o.ages), halflife)

	most := 0
	for _, n := range o.copies {
		most = max(most, n)
	}
	fmt.Fprintf(&text, "\nWhen the gene closes: how many cells have so many copies, and the Poisson law with the same mean\n")
	copyRows := [][]string{{"copies", "cells", "poisson"}}
	mean := s.level(float64(s.closes))
	for n, count := range o.copies {
		want := float64(s.cells) * poisson(mean, n)
		line := fmt.Sprintf("%4d  %6d  %8.1f  %s", n, count, want, strings.Repeat("#", int(40*float64(count)/float64(most)+0.5)))
		fmt.Fprintln(&text, strings.TrimRight(line, " "))
		copyRows = append(copyRows, []string{strconv.Itoa(n), strconv.Itoa(count), number(want)})
	}
	return result{
		text:   text.String(),
		tables: map[string][][]string{"course.csv": rows, "copies.csv": copyRows},
		summary: map[string]any{
			"simulated": true, "synthesis_per_min": s.synthesis, "decay_constant_per_min": short(s.decay), "cells": s.cells, "seed": s.seed,
			"steady_level_law": short(steady), "mean_when_the_gene_closes": short(o.mean[s.closes]), "variance_when_the_gene_closes": short(o.variance[s.closes]),
			"half_life_law_min": short(halflife), "half_gone_after_min": short(o.halfGone),
			"mean_age_law_min": short(1 / s.decay), "mean_age_min": short(average(o.ages)), "copies_made": len(o.ages),
		},
	}
}

// poisson gives the chance of n events when the mean is known.
func poisson(mean float64, n int) float64 {
	logFactorial, _ := math.Lgamma(float64(n) + 1)
	return math.Exp(float64(n)*math.Log(mean) - mean - logFactorial)
}
