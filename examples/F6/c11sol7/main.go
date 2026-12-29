// Five nests with four chicks each (made-up masses in g). The nests
// were drawn by chance, and the chicks of one nest are alike.
package main

import (
	"errors"
	"fmt"
	"log"
	"math/rand/v2"
	"slices"
)

type nest struct {
	chicks []float64 // masses in g
}

// mean comes from Chapter 5, Many things.
func mean(xs []float64) (float64, error) {
	if len(xs) == 0 {
		return 0, errors.New("mean of no values")
	}
	sum := 0.0
	for _, x := range xs {
		sum += x
	}
	return sum / float64(len(xs)), nil
}

// allChicks puts the chicks of all nests into one slice.
func allChicks(nests []nest) []float64 {
	var all []float64
	for _, n := range nests {
		all = append(all, n.chicks...)
	}
	return all
}

// drawChicks draws single chicks. It forgets the nests.
func drawChicks(dice *rand.Rand, nests []nest) []float64 {
	all := allChicks(nests)
	again := make([]float64, len(all))
	for i := range again {
		again[i] = all[dice.IntN(len(all))]
	}
	return again
}

// drawNests draws whole nests, each with all its chicks.
func drawNests(dice *rand.Rand, nests []nest) []float64 {
	var again []float64
	for range nests {
		n := nests[dice.IntN(len(nests))]
		again = append(again, n.chicks...)
	}
	return again
}

func main() {
	nests := []nest{
		{[]float64{410, 415, 405, 412}},
		{[]float64{372, 380, 377, 369}},
		{[]float64{398, 391, 402, 395}},
		{[]float64{440, 436, 447, 441}},
		{[]float64{385, 390, 379, 388}},
	}
	const seed, rounds = 11, 10000
	dice := rand.New(rand.NewPCG(seed, 1))
	var single, whole []float64
	for range rounds {
		a, err := mean(drawChicks(dice, nests))
		if err != nil {
			log.Fatal(err)
		}
		b, err := mean(drawNests(dice, nests))
		if err != nil {
			log.Fatal(err)
		}
		single, whole = append(single, a), append(whole, b)
	}
	slices.Sort(single)
	slices.Sort(whole)
	last := rounds - 251
	fmt.Println("seed", seed)
	fmt.Printf("chicks drawn: %.1f to %.1f g\n", single[250], single[last])
	fmt.Printf("nests drawn:  %.1f to %.1f g\n", whole[250], whole[last])
}
