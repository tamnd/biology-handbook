// Command roothair lets a nutrient drift through soil to a surface that takes it
// up. It is the simulation of P1, Chapter 5.
//
//	go run ./P1/roothair -out P1/roothair/out
//
// It has two modes. The mode distance has a flat layer of soil on a root. The
// program measures the time until half of the nutrient of the layer has arrived.
// Ten times the distance takes one hundred times as long.
//
// The mode root has a round root in soil, one time bare and one time with root
// hairs. The soil is cut into thin rings around the root. Nutrient goes from
// ring to ring by the law of Fick, and the surface of the root takes up all that
// arrives. In the rings that the hairs reach, each hair is a thin cylinder that
// takes up nutrient from its own share of the soil.
//
// Lengths are in mm and times in days. All amounts are shares of what the soil
// holds at the start, so 1 mm² of emptied soil around the root is 1 cm³ for each
// metre of root.
//
// It writes distance.csv, profile.csv, taken.csv and summary.json. With no -out
// it prints a few lines.
package main

import (
	"encoding/csv"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"math"
	"os"
	"path/filepath"
	"strconv"
)

func main() {
	if err := run(os.Args[1:], os.Stdout); err != nil {
		fmt.Fprintln(os.Stderr, "roothair:", err)
		os.Exit(1)
	}
}

// soil is a row of boxes that starts at a surface. The surface takes up all
// nutrient that reaches it, and nothing crosses the far end. In round soil the
// boxes are rings around a cylinder with the given radius. In flat soil the
// radius is 0, and each box has the area 1.
type soil struct {
	d      float64   // the diffusion coefficient, mm² for each day
	box    float64   // the width of a box
	radius float64   // of the root; 0 for flat soil
	inside []float64 // the share of the first amount that is left in each box
	sink   []float64 // what the hairs take from each box, for each day; may be nil

	bySurface, byHairs float64 // the nutrient taken so far
}

func newSoil(d, box, radius float64, boxes int) *soil {
	s := &soil{d: d, box: box, radius: radius, inside: make([]float64, boxes)}
	for i := range s.inside {
		s.inside[i] = 1
	}
	return s
}

// face is the area between box i - 1 and box i, for each mm along the root.
func (s *soil) face(i int) float64 {
	if s.radius == 0 {
		return 1
	}
	return 2 * math.Pi * (s.radius + float64(i)*s.box)
}

// size is the volume of box i, for each mm along the root.
func (s *soil) size(i int) float64 { return (s.face(i) + s.face(i+1)) / 2 * s.box }

// longest is the longest step in time in which no box gives away more than it
// has. The way from the first box to the surface is only half a box long.
func (s *soil) longest() float64 {
	worst := 0.0
	for i := range s.inside {
		out := s.face(i)
		if i == 0 {
			out *= 2
		}
		if i+1 < len(s.inside) {
			out += s.face(i + 1)
		}
		out *= s.d / s.box / s.size(i)
		if s.sink != nil {
			out += s.sink[i]
		}
		worst = math.Max(worst, out)
	}
	return 1 / worst
}

// step lets the nutrient move for the time dt.
func (s *soil) step(dt float64) {
	pull := s.d / s.box * dt
	arriving := pull * 2 * s.face(0) * s.inside[0] // to the surface
	s.bySurface += arriving
	from := arriving // what box i gives to the box on its inner side
	for i := range s.inside {
		change := -from
		if i+1 < len(s.inside) {
			from = pull * s.face(i+1) * (s.inside[i+1] - s.inside[i])
			change += from
		}
		if s.sink != nil {
			hairs := s.sink[i] * dt * s.inside[i] * s.size(i)
			s.byHairs += hairs
			change -= hairs
		}
		s.inside[i] += change / s.size(i)
	}
}

// follow lets the time go on, in equal steps that are short enough.
func (s *soil) follow(days float64) {
	steps := math.Ceil(days / (0.9 * s.longest()))
	for range int(steps) {
		s.step(days / steps)
	}
}

func (s *soil) taken() float64 { return s.bySurface + s.byHairs }

// left is the nutrient that is still in the soil, and start what it held.
func (s *soil) left() (left, start float64) {
	for i, c := range s.inside {
		left += c * s.size(i)
		start += s.size(i)
	}
	return left, start
}

// halfDistance is the distance from the surface at which half of the nutrient is
// left, on the straight line between two boxes.
func (s *soil) halfDistance() float64 {
	x, c := 0.0, 0.0
	for i, next := range s.inside {
		y := (float64(i) + 0.5) * s.box
		if next >= 0.5 {
			return x + (y-x)*(0.5-c)/(next-c)
		}
		x, c = y, next
	}
	return x
}

// halfTime is the time until half of the nutrient of a flat layer has arrived.
func halfTime(d, thickness, box float64) float64 {
	s := newSoil(d, box, 0, int(math.Round(thickness/box)))
	dt := 0.9 * s.longest()
	for t := 0.0; ; t += dt {
		before := s.taken()
		s.step(dt)
		if after := s.taken(); after >= thickness/2 {
			return t + dt*(thickness/2-before)/(after-before)
		}
	}
}

// exactShare is the exact share of the nutrient that is left in a flat layer
// after a time, as a sum of waves (Crank, The Mathematics of Diffusion).
func exactShare(d, thickness, t float64) float64 {
	sum := 0.0
	for k := 0; k < 200; k++ {
		m := float64(2*k+1) * math.Pi
		sum += 8 / (m * m) * math.Exp(-m*m*d*t/(4*thickness*thickness))
	}
	return sum
}

// exactHalfTime solves exactShare = 1/2. The answer is 0.1967 thickness²/D.
func exactHalfTime(d, thickness float64) float64 {
	low, high := 0.0, thickness*thickness/d
	for range 60 {
		if mid := (low + high) / 2; exactShare(d, thickness, mid) > 0.5 {
			low = mid
		} else {
			high = mid
		}
	}
	return low
}

// root is a piece of root. Its hairs stand straight out from it.
type root struct {
	radius     float64 // mm
	hairs      float64 // for each mm of root
	length     float64 // of a hair, mm
	hairRadius float64 // mm
}

// share is the radius of the cylinder of soil that belongs to one hair, at the
// distance r from the middle of the root. The hairs share the whole ring: hairs
// times pi share² = 2 pi r. So the shares grow further out, like the gaps
// between the bristles of a round brush.
func (k root) share(r float64) float64 { return math.Sqrt(2 * r / k.hairs) }

// pull is the part of the nutrient that a hair takes from its own soil for each
// day, when the soil around it loses nutrient evenly:
//
//	2 D / (share² (ln(share/hair radius) - 3/4))
func pull(d, share, hair float64) float64 {
	return 2 * d / (share * share * (math.Log(share/hair) - 0.75))
}

// inSoil puts the root into soil that reaches far beyond the hairs, 7 times the
// length sqrt(D t). With no hairs the sink stays nil.
func (k root) inSoil(d, days, box float64) *soil {
	far := k.length + 7*math.Sqrt(d*days)
	s := newSoil(d, box, k.radius, int(math.Ceil(far/box)))
	if k.hairs == 0 || k.length == 0 {
		return s
	}
	s.sink = make([]float64, len(s.inside))
	for i := range s.sink {
		// The part of the box that the hairs reach.
		reach := min(1, max(0, k.length/box-float64(i)))
		r := k.radius + (float64(i)+0.5)*box
		s.sink[i] = reach * pull(d, k.share(r), k.hairRadius)
	}
	return s
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("roothair", flag.ContinueOnError)
	fs.SetOutput(w)
	mode := fs.String("mode", "both", "what to print: distance, root or both")
	d := fs.Float64("d", 0.00864, "the diffusion coefficient in soil, in mm² for each day; the default is 1e-9 cm²/s, for phosphate")
	thickness := fs.Float64("distance", 0.1, "the smallest thickness of the flat layer, in mm")
	days := fs.Float64("days", 5, "the time of the root in the soil")
	radius := fs.Float64("radius", 0.145, "the radius of the root, in mm")
	hairs := fs.Float64("hairs", 49, "the number of hairs for each mm of root")
	length := fs.Float64("length", 0.5, "the length of a hair, in mm")
	hairRadius := fs.Float64("hairradius", 0.005, "the radius of a hair, in mm")
	out := fs.String("out", "", "the folder for the output; with none, the program prints a few lines")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if *mode != "distance" && *mode != "root" && *mode != "both" {
		return errors.New("-mode must be distance, root or both")
	}
	for _, x := range []float64{*d, *thickness, *days} {
		if !(x >= 1e-6 && x <= 1000) {
			return errors.New("-d, -distance and -days must be from 1e-6 to 1000")
		}
	}
	if !(*radius >= 0.01 && *radius <= 10 && *length >= 0 && *length <= 10 && *hairs >= 0 && *hairRadius >= 0.0005 && *hairRadius <= 0.1) {
		return errors.New("-radius must be from 0.01 to 10, -length from 0 to 10, -hairs 0 or more and -hairradius from 0.0005 to 0.1")
	}
	k := root{*radius, *hairs, *length, *hairRadius}
	if k.hairs > 0 && k.share(k.radius) < 5*k.hairRadius {
		return errors.New("the hairs stand too close: each one needs soil out to 5 times its radius")
	}
	type row struct{ distance, time, exact float64 }
	var layers []row
	for _, m := range []float64{1, 2, 5, 10} {
		l := m * *thickness
		layers = append(layers, row{l, halfTime(*d, l, *thickness/20), exactHalfTime(*d, l)})
	}
	first, last := layers[0], layers[len(layers)-1]
	if *out == "" && *mode != "root" {
		for _, l := range layers {
			fmt.Fprintf(w, "A layer of %g mm of soil: half of its nutrient reaches the root in %s.\n", l.distance, span(l.time))
		}
		fmt.Fprintf(w, "Ten times the distance takes %.4g times as long.\n", last.time/first.time)
		if *mode == "distance" {
			return nil
		}
	}

	// The box must be small beside the way that the nutrient goes.
	reach := math.Sqrt(*d * *days)
	box := math.Min(0.005, reach/20)
	if (k.length+7*reach)/box > 5000 {
		return errors.New("the nutrient goes too far for the thin rings: take fewer days or a smaller -d")
	}

	bareRoot := k
	bareRoot.hairs = 0
	bare, hairy := bareRoot.inSoil(*d, *days, box), k.inSoil(*d, *days, box)
	const points = 50
	taken := [][]string{{"day", "without_hairs_cm3_per_m", "with_hairs_cm3_per_m", "with_hairs_by_the_hairs_cm3_per_m", "with_over_without"}, {"0", "0", "0", "0", ""}}
	for i := range points {
		bare.follow(*days / points)
		hairy.follow(*days / points)
		taken = append(taken, []string{num(*days * float64(i+1) / points), num(bare.taken()), num(hairy.taken()), num(hairy.byHairs), num(hairy.taken() / bare.taken())})
	}
	rootSide := 2 * math.Pi * k.radius
	hairSide := k.hairs * 2 * math.Pi * k.hairRadius * k.length

	if *out == "" {
		fmt.Fprintf(w, "A root of radius %g mm after %g days, for each metre of root:\n", k.radius, *days)
		fmt.Fprintf(w, "  without hairs: the nutrient of %.3g cm³ of soil; half is gone at %.2g mm from the root\n", bare.taken(), bare.halfDistance())
		fmt.Fprintf(w, "  with %g hairs of %g mm on each mm: the nutrient of %.3g cm³; half is gone at %.2g mm\n", k.hairs, k.length, hairy.taken(), hairy.halfDistance())
		fmt.Fprintf(w, "The hairs give the root %.3g times the surface and %.3g times the nutrient.\n", 1+hairSide/rootSide, hairy.taken()/bare.taken())
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated: go run ./P1/roothair -d %g -distance %g -days %g -radius %g -hairs %g -length %g -hairradius %g -out P1/roothair/out\n",
		*d, *thickness, *days, k.radius, k.hairs, k.length, k.hairRadius)
	times := [][]string{{"distance_mm", "days_to_half", "exact_days_to_half", "times_the_first"}}
	for _, l := range layers {
		times = append(times, []string{num(l.distance), num(l.time), num(l.exact), num(l.time / first.time)})
	}
	profile := [][]string{{"distance_from_root_mm", "left_without_hairs", "left_with_hairs"}}
	for i := range bare.inside {
		profile = append(profile, []string{num((float64(i) + 0.5) * box), num(bare.inside[i]), num(hairy.inside[i])})
	}
	for name, rows := range map[string][][]string{"distance.csv": times, "profile.csv": profile, "taken.csv": taken} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "d_mm2_per_day": *d,
		"near_mm": first.distance, "far_mm": last.distance, "near_days_to_half": round(first.time), "far_days_to_half": round(last.time),
		"far_over_near": round(last.time / first.time), "days": *days, "root_radius_mm": k.radius, "hairs_per_mm": k.hairs, "hair_length_mm": k.length,
		"without_hairs_cm3_per_m": round(bare.taken()), "with_hairs_cm3_per_m": round(hairy.taken()), "by_the_hairs_cm3_per_m": round(hairy.byHairs),
		"with_over_without": round(hairy.taken() / bare.taken()), "surface_with_over_without": round(1 + hairSide/rootSide),
		"half_gone_without_hairs_mm": round(bare.halfDistance()), "half_gone_with_hairs_mm": round(hairy.halfDistance()),
	})
}

// span writes a time in days, hours or minutes.
func span(days float64) string {
	switch {
	case days >= 1:
		return fmt.Sprintf("%.3g days", days)
	case days*24 >= 1:
		return fmt.Sprintf("%.3g hours", days*24)
	default:
		return fmt.Sprintf("%.3g minutes", days*24*60)
	}
}

func round(x float64) float64 { return math.Round(x*1e4) / 1e4 }

// num writes a number with six significant digits.
func num(x float64) string { return strconv.FormatFloat(x, 'g', 6, 64) }

func writeJSON(path string, v any) error {
	data, err := json.MarshalIndent(v, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(path, append(data, '\n'), 0o644)
}

func writeCSV(path, comment string, rows [][]string) error {
	f, err := os.Create(path)
	if err != nil {
		return err
	}
	defer f.Close()
	if _, err := f.WriteString(comment); err != nil {
		return err
	}
	if err := csv.NewWriter(f).WriteAll(rows); err != nil {
		return err
	}
	return f.Close()
}
