package main

import (
	"fmt"
	"os"
	"strings"
)

// drawMonths draws one bar for each month, as an SVG picture.
func drawMonths(name string, counts map[string]int) error {
	var b strings.Builder
	fmt.Fprintln(&b, `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 290" font-family="sans-serif" font-size="14">`)
	fmt.Fprintln(&b, `<text x="20" y="20">Records of tree sparrows, Viet Nam, 2023</text>`)
	for i, month := range months {
		n := counts[fmt.Sprintf("%02d", i+1)]
		x := 20 + 41*i
		fmt.Fprintf(&b, "<rect x=\"%d\" y=\"%d\" width=\"30\" height=\"%d\" fill=\"#b5651d\"/>\n", x, 260-n, n)
		fmt.Fprintf(&b, "<text x=\"%d\" y=\"%d\" text-anchor=\"middle\">%d</text>\n", x+15, 255-n, n)
		fmt.Fprintf(&b, "<text x=\"%d\" y=\"280\" text-anchor=\"middle\">%s</text>\n", x+15, month)
	}
	fmt.Fprintln(&b, "</svg>")
	return os.WriteFile(name, []byte(b.String()), 0o644)
}
