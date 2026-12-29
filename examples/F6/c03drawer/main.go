// Ten thousand beans with made-up masses, one question for each.
package main

import "fmt"

func main() {
	// region loop
	heavy := 0
	for seed := range 10000 {
		massMilligrams := 200 + seed*93%301
		if massMilligrams > 350 {
			heavy++
		}
	}
	fmt.Println(heavy, "beans of 10000 are heavy enough to sow")
	// endregion
}
