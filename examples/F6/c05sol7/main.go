// A program of another person, with names that say little.
package main

import "fmt"

// region strange
func f(xs []string) []string {
	m := map[string]bool{}
	ys := []string{}
	for _, x := range xs {
		if !m[x] {
			m[x] = true
			ys = append(ys, x)
		}
	}
	return ys
}

// endregion

func main() {
	ys := f([]string{"dove", "sparrow", "dove", "egret", "sparrow"})
	fmt.Println(len(ys), ys)
}
