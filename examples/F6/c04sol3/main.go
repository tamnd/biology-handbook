package main

import "fmt"

// region program
// gcOfKnown gives the share of G and C among the letters that
// are known (A, C, G, T), and the number of letters N.
func gcOfKnown(s string) (float64, int, error) {
	gc, known, unknown := 0, 0, 0
	for i := range len(s) {
		switch s[i] {
		case 'G', 'C':
			gc++
			known++
		case 'A', 'T':
			known++
		case 'N':
			unknown++
		default:
			return 0, 0, fmt.Errorf("letter %q at place %d",
				s[i], i+1)
		}
	}
	if known == 0 {
		return 0, unknown, fmt.Errorf("no known letter")
	}
	return float64(gc) / float64(known), unknown, nil
}

// endregion

func main() {
	fmt.Println(gcOfKnown("GGNAAT"))
	fmt.Println(gcOfKnown("NNN"))
	fmt.Println(gcOfKnown("GGXA"))
}
