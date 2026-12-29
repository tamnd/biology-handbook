// Nan shows an axis whose two ends are the same value.
package main

import "fmt"

func place(v, lo, hi, from, to float64) float64 {
	return from + (v-lo)/(hi-lo)*(to-from)
}

func main() {
	fmt.Println("x =", place(181, 181, 181, 60, 385))
	fmt.Println("x =", place(190, 181, 181, 60, 385))
}
