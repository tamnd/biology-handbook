package main

import "math/rand/v2"

func newRandom() *rand.Rand {
	return rand.New(rand.NewPCG(8, 1))
}
