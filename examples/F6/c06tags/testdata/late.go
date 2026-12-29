// The distance between short DNA tags, and the tag that is nearest
// to a read.
package main

import "fmt"

// region distance
// hammingDistance gives the number of places where x and y have
// different letters. The two must have the same length.
func hammingDistance(x, y string) (int, error) {
	if len(x) != len(y) {
		return 0, fmt.Errorf("%q and %q differ in length", x, y)
	}
	places := 0
	for i := 1; i < len(x); i++ {
		if x[i] != y[i] {
			places++
		}
	}
	return places, nil
}

// endregion

// region ponds
func main() {
	tags := []string{"AAGAGG", "CCAATC", "CGCATT", "ACCGAA"}
	for _, read := range []string{"CCAATC", "CCAATT", "CCCATT"} {
		fmt.Print(read, ":")
		for _, tag := range tags {
			places, err := hammingDistance(read, tag)
			if err != nil {
				fmt.Println(err)
				return
			}
			fmt.Print("  ", places)
		}
		fmt.Println()
	}
}

// endregion
