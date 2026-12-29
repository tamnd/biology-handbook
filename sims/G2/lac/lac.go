package main

import (
	"fmt"
	"strings"
)

// A dna is one piece of DNA with the lac genes and what controls them. Each
// field holds the sign that is written after the letter: '+' is healthy and '-'
// is broken or not there.
type dna struct {
	i byte // lacI, the repressor: '+', '-', or 's' for one that cannot feel the inducer
	p byte // the promoter: '+' or '-'
	o byte // the operator: '+', or 'c' for one that the repressor cannot hold
	z byte // lacZ, the enzyme that cuts lactose and also makes the inducer from it
	y byte // lacY, the carrier that lets lactose in
	c byte // the gene of CAP; it lies far from the lac genes
}

// A genotype is the DNA of a cell: one piece, or two in a partial diploid.
type genotype []dna

// A flask is what the cells live on. In each flask there is also a food that has
// nothing to do with the lac genes.
type flask struct {
	name                   string
	lactose, iptg, glucose bool
}

var flasks = []flask{
	{name: "no sugar"},
	{name: "lactose", lactose: true},
	{name: "IPTG", iptg: true},
	{name: "glucose", glucose: true},
	{name: "glu+lac", glucose: true, lactose: true},
	{name: "glu+IPTG", glucose: true, iptg: true},
}

// effects says which of the two effects of glucose count.
type effects struct {
	door   bool // glucose stops the carrier, so lactose stays out
	helper bool // glucose leaves CAP without cyclic AMP, so CAP does not help
}

// A level says how strongly genes are read.
type level int

const (
	off  level = iota // the repressor holds the operator, or something is broken
	low               // nothing is in the way, but CAP does not help
	high              // nothing is in the way, and CAP helps
)

func (l level) String() string { return [...]string{"off", "low", "high"}[l] }

// some tells whether at least one piece of DNA has the property.
func (g genotype) some(has func(dna) bool) bool {
	for _, d := range g {
		if has(d) {
			return true
		}
	}
	return false
}

// inducer tells whether there is an inducer in the cell. IPTG gets in by itself
// and needs no enzyme. Lactose needs the carrier to come in and LacZ to become
// the inducer. A gene that is off still makes a few copies of its protein, and
// they are enough for a start.
func inducer(g genotype, f flask, e effects) bool {
	carrier := g.some(func(d dna) bool { return d.p == '+' && d.y == '+' })
	enzyme := g.some(func(d dna) bool { return d.p == '+' && d.z == '+' })
	shut := f.glucose && e.door
	return f.iptg || f.lactose && carrier && enzyme && !shut
}

// repressor tells whether there is a repressor in the cell that holds healthy
// operators. It is a protein, so the DNA it comes from does not matter.
func repressor(g genotype, induced bool) bool {
	return g.some(func(d dna) bool { return d.i == 's' || d.i == '+' && !induced })
}

// helped tells whether CAP helps the polymerase.
func helped(g genotype, f flask, e effects) bool {
	return g.some(func(d dna) bool { return d.c == '+' }) && !(f.glucose && e.helper)
}

// read gives the level of the lac genes on one piece of DNA. Only its own
// promoter and operator count.
func (d dna) read(held, help bool) level {
	switch {
	case d.p != '+', held && d.o == '+':
		return off
	case help:
		return high
	}
	return low
}

// product gives the level of lacZ, lacY or the message in the whole cell. That
// is the level of the best DNA that has a working copy.
func product(g genotype, f flask, e effects, show string) level {
	held, help := repressor(g, inducer(g, f, e)), helped(g, f, e)
	best := off
	for _, d := range g {
		if show == "lacZ" && d.z != '+' || show == "lacY" && d.y != '+' {
			continue
		}
		best = max(best, d.read(held, help))
	}
	return best
}

// parse reads a genotype such as "I- O+ Z+ / I+ O+ Z-". All that is not named on
// the first DNA is healthy. On the second DNA a gene that is not named is
// missing, and a promoter or operator that is not named is healthy.
func parse(text string) (genotype, error) {
	pieces := strings.Split(text, "/")
	if len(pieces) > 2 {
		return nil, fmt.Errorf("%q has more than two pieces of DNA", text)
	}
	var g genotype
	for n, piece := range pieces {
		d := dna{'+', '+', '+', '+', '+', '+'}
		if n == 1 {
			d = dna{'-', '+', '+', '-', '-', '-'}
		}
		named := strings.Fields(piece)
		if len(named) == 0 {
			return nil, fmt.Errorf("a piece of DNA in %q is empty", text)
		}
		seen := ""
		for _, word := range named {
			if err := d.set(word); err != nil {
				return nil, err
			}
			if strings.Contains(seen, word[:1]) {
				return nil, fmt.Errorf("%s is named twice on one DNA", word[:1])
			}
			seen += word[:1]
		}
		g = append(g, d)
	}
	return g, nil
}

// set takes one word, such as "Oc".
func (d *dna) set(word string) error {
	places := map[string]*byte{"I": &d.i, "P": &d.p, "O": &d.o, "Z": &d.z, "Y": &d.y, "C": &d.c}
	signs := map[string]string{"I": "+-s", "P": "+-", "O": "+c", "Z": "+-", "Y": "+-", "C": "+-"}
	if len(word) != 2 || places[word[:1]] == nil || !strings.Contains(signs[word[:1]], word[1:]) {
		return fmt.Errorf("%q is not one of I+ I- Is, P+ P-, O+ Oc, Z+ Z-, Y+ Y-, C+ C-", word)
	}
	*places[word[:1]] = word[1]
	return nil
}

// genotypes are the rows of the table. The first eight are the lines of the
// chapter, in its order.
var genotypes = []string{
	"I+ O+ Z+",
	"I- O+ Z+",
	"I+ Oc Z+",
	"I+ O+ Z-",
	"I- O+ Z+ / I+ O+ Z-",
	"I+ Oc Z+ / I+ O+ Z-",
	"I+ Oc Z- / I+ O+ Z+",
	"I- Oc Z- / I+ O+ Z+",
	"Is O+ Z+",
	"Is O+ Z+ / I+ O+ Z-",
	"Is Oc Z+ / I+ O+ Z+",
	"Y-",
	"P-",
	"C-",
}

// table gives the level for each genotype and flask, and looks at two rules in
// all cells that the letters can write.
func table(e effects, show string) result {
	var text strings.Builder
	fmt.Fprintf(&text, "How strongly the cell makes %s. %s\n\n", what(show), e)
	head := []string{"line", "genotype"}
	for _, f := range flasks {
		head = append(head, f.name)
	}
	fmt.Fprintln(&text, inColumns(head))
	rows := [][]string{head}
	count := map[string]int{}
	for n, name := range genotypes {
		g, err := parse(name)
		if err != nil {
			panic(err) // the list is part of the program
		}
		row := []string{fmt.Sprint(n + 1), name}
		for _, f := range flasks {
			l := product(g, f, e, show).String()
			row = append(row, l)
			count[l]++
		}
		fmt.Fprintln(&text, inColumns(row))
		rows = append(rows, row)
	}
	fmt.Fprint(&text, "\nA slash parts the two pieces of DNA of a partial diploid. What is not named is healthy.\n")
	fmt.Fprint(&text, "Is is a repressor that cannot feel the inducer. Oc is an operator that no repressor can hold.\n")

	recessive, ofRecessive := oneBrokenRepressor(e)
	neighbour, ofNeighbour := brokenOperator(e)
	fmt.Fprint(&text, "\nTwo rules, looked at in all partial diploids that these letters can write:\n")
	fmt.Fprintf(&text, "One of two repressor genes is broken: %d of %d cells do the same as with two healthy ones, in each flask.\n", recessive, ofRecessive)
	fmt.Fprintf(&text, "Oc lies on the same DNA as a working lacZ: %d of %d cells have lacZ high in each flask without glucose.\n", neighbour, ofNeighbour)
	return result{
		text: text.String(), tables: map[string][][]string{"table.csv": rows},
		summary: map[string]any{
			"simulated": true, "show": show, "glucose_keeps_lactose_out": e.door, "glucose_stops_the_help_of_cap": e.helper,
			"boxes_off": count["off"], "boxes_low": count["low"], "boxes_high": count["high"],
			"one_broken_repressor_gene_cells": ofRecessive, "one_broken_repressor_gene_as_healthy": recessive,
			"broken_operator_beside_lacz_cells": ofNeighbour, "broken_operator_beside_lacz_high_without_glucose": neighbour,
		},
	}
}

// inColumns sets one row of the table: the line, the genotype and the flasks.
func inColumns(row []string) string {
	line := fmt.Sprintf("%4s  %-20s", row[0], row[1])
	for _, field := range row[2:] {
		line += fmt.Sprintf("  %-8s", field)
	}
	return strings.TrimRight(line, " ")
}

func what(show string) string {
	if show == "message" {
		return "the lac message"
	}
	return "L" + show[1:]
}

func (e effects) String() string {
	switch {
	case e.door && e.helper:
		return "Glucose keeps lactose out and takes away the help of CAP."
	case e.door:
		return "Glucose keeps lactose out. It does nothing to CAP."
	}
	return "Glucose takes away the help of CAP. It does not keep lactose out."
}

// explain follows one genotype through all flasks and gives the reasons.
func explain(g genotype, e effects, show string) result {
	var text strings.Builder
	for n, d := range g {
		fmt.Fprintf(&text, "DNA %d: I%c P%c O%c Z%c Y%c", n+1, d.i, d.p, d.o, d.z, d.y)
		if n == 0 {
			fmt.Fprintf(&text, ", and C%c", d.c)
		}
		fmt.Fprintln(&text)
	}
	fmt.Fprintf(&text, "%s\n\n%-8s  %-8s  %-9s  %-5s", e, "flask", "inducer", "repressor", "CAP")
	head := []string{"flask", "inducer", "repressor", "cap"}
	for n := range g {
		fmt.Fprintf(&text, "  %-5s", fmt.Sprintf("DNA %d", n+1))
		head = append(head, fmt.Sprintf("dna_%d", n+1))
	}
	fmt.Fprintf(&text, "  %s\n", strings.TrimPrefix(what(show), "the lac "))
	rows := [][]string{append(head, show)}
	summary := map[string]any{"simulated": true, "show": show, "glucose_keeps_lactose_out": e.door, "glucose_stops_the_help_of_cap": e.helper}
	for _, f := range flasks {
		induced := inducer(g, f, e)
		held, help := repressor(g, induced), helped(g, f, e)
		row := []string{f.name, pick(induced, "inside", "none"), pick(held, "holds", "no hold"), pick(help, "helps", "idle")}
		fmt.Fprintf(&text, "%-8s  %-8s  %-9s  %-5s", row[0], row[1], row[2], row[3])
		for _, d := range g {
			l := d.read(held, help).String()
			fmt.Fprintf(&text, "  %-5s", l)
			row = append(row, l)
		}
		answer := product(g, f, e, show).String()
		fmt.Fprintf(&text, "  %s\n", answer)
		rows = append(rows, append(row, answer))
		summary[f.name] = answer
	}
	return result{text: text.String(), tables: map[string][][]string{"table.csv": rows}, summary: summary}
}

func pick(yes bool, a, b string) string {
	if yes {
		return a
	}
	return b
}

// every gives all pieces of DNA that the letters can write, without the gene of
// CAP: 3 kinds of lacI and 2 kinds of each of the other four, so 48.
func every() []dna {
	var all []dna
	for _, i := range []byte("+-s") {
		for _, p := range []byte("+-") {
			for _, o := range []byte("+c") {
				for _, z := range []byte("+-") {
					for _, y := range []byte("+-") {
						all = append(all, dna{i, p, o, z, y, '-'})
					}
				}
			}
		}
	}
	return all
}

// diploids calls visit for each pair of pieces of DNA, with a healthy gene of
// CAP on the first.
func diploids(visit func(genotype)) {
	for _, a := range every() {
		for _, b := range every() {
			a.c = '+'
			visit(genotype{a, b})
		}
	}
}

// oneBrokenRepressor looks at each partial diploid with one healthy and one
// broken repressor gene. It counts the cells that do the same in each flask as a
// cell in which both are healthy.
func oneBrokenRepressor(e effects) (same, all int) {
	diploids(func(g genotype) {
		if g[0].i == 's' || g[1].i == 's' || g[0].i == g[1].i {
			return
		}
		healthy := genotype{g[0], g[1]}
		healthy[0].i, healthy[1].i = '+', '+'
		all++
		for _, f := range flasks {
			if product(g, f, e, "lacZ") != product(healthy, f, e, "lacZ") {
				return
			}
		}
		same++
	})
	return same, all
}

// brokenOperator looks at each partial diploid with a changed operator on the
// same DNA as a working promoter and a working lacZ. It counts the cells in which
// lacZ is high in each flask without glucose.
func brokenOperator(e effects) (on, all int) {
	beside := func(d dna) bool { return d.p == '+' && d.o == 'c' && d.z == '+' }
	diploids(func(g genotype) {
		if !g.some(beside) {
			return
		}
		all++
		for _, f := range flasks {
			if !f.glucose && product(g, f, e, "lacZ") != high {
				return
			}
		}
		on++
	})
	return on, all
}
