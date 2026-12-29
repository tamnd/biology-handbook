// Made-up peas: one wrinkled pea after each three round ones.
package main

import "fmt"

func main() {
	// region loop
	round, wrinkled := 0, 0
	for seed := range 7324 {
		if seed%4 == 3 {
			wrinkled++
		} else {
			round++
		}
	}
	fmt.Println(round, "round,", wrinkled, "wrinkled")
	// endregion
}
