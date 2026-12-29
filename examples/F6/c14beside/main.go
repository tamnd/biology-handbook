// The Go side of the small facts that Chapter 14 states beside Python.
package main

import "fmt"

func main() {
	birds := map[string]int{"Adelie": 151}
	masses := []float64{3750, 3800}
	masses = append(masses, 3250)
	fmt.Println(7/2, -7/2, 7.0/2)
	fmt.Println(birds["Adelie"], birds["Gentoo"])
	fmt.Println(masses, len(masses), masses[0:2])
}
