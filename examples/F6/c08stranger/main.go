package main

import (
	"fmt"
	"os"
)

// region program
func f(s string) int {
	n := 0
	for k := 1; k < len(s); k++ {
		if s[k-1] == 'C' && s[k] == 'G' {
			n++
		}
	}
	return n
}

// endregion

func main() {
	for _, s := range os.Args[1:] {
		fmt.Println(s, f(s))
	}
}
