package main

import "fmt"

// region program
func f(s string) int {
	best, now := 0, 0
	for i := range len(s) {
		if i > 0 && s[i] == s[i-1] {
			now++
		} else {
			now = 1
		}
		if now > best {
			best = now
		}
	}
	return best
}

// endregion

func main() {
	fmt.Println(f("ACCGTTTTGA"))
	fmt.Println(f("GGGCGGCGACCT"))
	fmt.Println(f(""))
}
