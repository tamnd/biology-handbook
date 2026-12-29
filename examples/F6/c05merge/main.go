// One species under two keys, and the repair.
package main

import "fmt"

func main() {
	counts := map[string]int{"tree sparrow": 4, "Tree sparrow": 2}
	fmt.Println(counts)
	// region merge
	counts["tree sparrow"] += counts["Tree sparrow"]
	delete(counts, "Tree sparrow")
	// endregion
	fmt.Println(counts)
}
