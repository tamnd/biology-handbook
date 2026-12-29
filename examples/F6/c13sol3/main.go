// Two ways to count what two lists have in common.
package main

import "fmt"

// region stranger
func f(a, b []string) int {
	n := 0
	for _, x := range a {
		for _, y := range b {
			if x == y {
				n++
			}
		}
	}
	return n
}

// endregion

// region shared
// countShared tells how many names of one list stand in the other.
// Each list names a species once.
func countShared(garden, park []string) int {
	inGarden := map[string]bool{}
	for _, name := range garden {
		inGarden[name] = true
	}
	shared := 0
	for _, name := range park {
		if inGarden[name] {
			shared++
		}
	}
	return shared
}

// endregion

func main() {
	garden := []string{"daisy", "clover", "nettle", "dandelion"}
	park := []string{"clover", "plantain", "daisy"}
	fmt.Println(f(garden, park), countShared(garden, park))
}
