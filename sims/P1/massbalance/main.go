// Command massbalance keeps the account of a growing bean: carbon dioxide and
// water in, sugar and oxygen out, and the way back at night. It is the
// simulation of P1, Chapter 1.
//
//	go run ./P1/massbalance -out P1/massbalance/out
//
// All dry matter is counted as sugar units, CH2O. One unit is made from one
// molecule of carbon dioxide and one of water, and one oxygen molecule is set
// free. Respiration is the same step backwards:
//
//	CO2 + H2O -> CH2O + O2, by mass 44 + 18 = 30 + 32
//
// The leaves make sugar in the hours of light. Each living part uses sugar for
// its upkeep in each hour, by day and by night, and each growing part uses some
// for the work of growth. A seedling lives on the stores of its seed until its
// leaves open.
//
// The program counts molecules in whole numbers, in nanomoles, so the account
// closes to the last nanogram. The numbers of the bean are round and made up.
//
// It writes daily.csv, hourly.csv (one day, hour by hour) and summary.json. With
// no -out it prints the account in a few lines.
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
		fmt.Fprintln(os.Stderr, "massbalance:", err)
		os.Exit(1)
	}
}

// atoms counts the atoms of carbon, hydrogen and oxygen in one molecule.
type atoms struct{ c, h, o int64 }

// mass is the mass of one mole in grams, with the round masses 12, 1 and 16.
// It is also the mass of one nanomole in nanograms.
func (a atoms) mass() int64 { return 12*a.c + a.h + 16*a.o }

var (
	carbonDioxide = atoms{1, 0, 2}
	water         = atoms{0, 2, 1}
	sugarUnit     = atoms{1, 2, 1}
	oxygen        = atoms{0, 0, 2}
)

const (
	nano = 1e9 // nanomoles in a mole, and nanograms in a gram

	embryoShare = 0.1   // the part of the seed that is living tissue at the start
	storeDays   = 10    // the stores of the seed are used up evenly in this time
	leafDay     = 8     // the leaves open after this number of days
	leafShare   = 0.5   // the part of the tissue that is leaf
	leafArea    = 0.025 // m² of leaf for each g of leaf
	ground      = 0.05  // m² of ground that the plant can cover
	shade       = 0.7   // how strongly a layer of leaves shades the next one
	spendShare  = 0.05  // the part of the free sugar that goes into growth in an hour
	built       = 0.75  // the part of this sugar that becomes tissue; the rest is respired
)

// setting holds the numbers that the reader can change.
type setting struct {
	days, light int
	seed        float64 // g, dry
	rate        float64 // µmol of CO2 for each m² of leaf in full light and second
	upkeep      float64 // g of sugar for each g of tissue and day
}

// flow counts sugar units, in nmol, that are made in light and respired in the
// light hours and in the dark hours.
type flow struct{ made, lightUsed, darkUsed int64 }

func (f flow) used() int64 { return f.lightUsed + f.darkUsed }

func (f *flow) add(g flow) {
	f.made += g.made
	f.lightUsed += g.lightUsed
	f.darkUsed += g.darkUsed
}

// Masses in ng that go into the plant and out of it, by the two reactions.
func (f flow) in() int64 {
	return f.made*(carbonDioxide.mass()+water.mass()) + f.used()*oxygen.mass()
}

func (f flow) out() int64 {
	return f.made*oxygen.mass() + f.used()*(carbonDioxide.mass()+water.mass())
}

// plant holds the dry matter in nmol of sugar units: the stores of the seed, the
// free sugar and the living tissue.
type plant struct {
	stores, free, tissue int64
	starved              bool
}

func (p plant) dry() int64 { return p.stores + p.free + p.tissue }

// day is the account of one day. Before and after are the dry matter in nmol.
type day struct {
	flow
	before, after int64
	hours         [24]flow
}

// gap is what goes in, minus what comes out, minus what the plant gains, in ng.
// It must be zero.
func (d day) gap() int64 {
	return d.in() - d.out() - (d.after-d.before)*sugarUnit.mass()
}

// grams turns nmol of a substance into g.
func grams(n int64, a atoms) float64 { return float64(n*a.mass()) / nano }

// part is a share of a whole number of molecules, rounded.
func part(n int64, share float64) int64 { return int64(math.Round(float64(n) * share)) }

// lit says if an hour of the day is light. Noon is in the middle of the light.
func (s setting) lit(hour int) bool {
	dawn := (24 - s.light) / 2
	return hour >= dawn && hour < dawn+s.light
}

// leafSugar is the sugar that the leaves make in one hour of light, in nmol.
// Leaves shade each other, so the light that is caught comes closer and closer
// to a limit as the leaves cover the ground.
func (s setting) leafSugar(tissue int64) int64 {
	layers := grams(tissue, sugarUnit) * leafShare * leafArea / ground
	return int64(math.Round(s.rate * 1000 * 3600 * ground * (1 - math.Exp(-shade*layers)) / shade))
}

// seedling is the plant at the start.
func (s setting) seedling() plant {
	units := int64(math.Round(s.seed * nano / float64(sugarUnit.mass())))
	embryo := part(units, embryoShare)
	return plant{stores: units - embryo, tissue: embryo}
}

// grow follows the plant day by day. It stops on the day on which the plant has
// no sugar left for its upkeep.
func (s setting) grow() []day {
	p := s.seedling()
	eachHour := p.stores/(storeDays*24) + 1
	var days []day
	for n := range s.days {
		d := day{before: p.dry()}
		for h := range d.hours {
			d.hours[h] = p.hour(s, s.lit(h), n >= leafDay, eachHour)
			d.add(d.hours[h])
			if p.starved {
				break
			}
		}
		d.after = p.dry()
		days = append(days, d)
		if p.starved {
			break
		}
	}
	return days
}

// hour lets the plant live for one hour. It makes sugar, pays its upkeep and
// puts a part of the free sugar into new tissue.
func (p *plant) hour(s setting, light, leaves bool, eachHour int64) flow {
	var f flow
	if light && leaves {
		f.made = s.leafSugar(p.tissue)
	}
	moved := min(eachHour, p.stores)
	p.stores -= moved
	p.free += moved + f.made

	used := part(p.tissue, s.upkeep/24)
	if used > p.free {
		used, p.starved = p.free, true
	}
	p.free -= used

	spent := part(p.free, spendShare)
	tissue := part(spent, built)
	p.free -= spent
	p.tissue += tissue
	used += spent - tissue
	if light {
		f.lightUsed = used
	} else {
		f.darkUsed = used
	}
	return f
}

func run(args []string, w io.Writer) error {
	fs := flag.NewFlagSet("massbalance", flag.ContinueOnError)
	fs.SetOutput(w)
	days := fs.Int("days", 60, "the number of days, from 1 to 200")
	light := fs.Int("light", 12, "the hours of light in a day, an even number from 0 to 24")
	seed := fs.Float64("seed", 0.4, "the dry mass of the seed, in g")
	rate := fs.Float64("rate", 15, "the carbon dioxide that a leaf takes in full light, in µmol for each m² and second")
	upkeep := fs.Float64("upkeep", 0.02, "the sugar that a g of tissue uses for its upkeep in a day, in g")
	out := fs.String("out", "", "the folder for the output; with none, the program prints the account")
	if err := fs.Parse(args); err != nil {
		return err
	}
	switch {
	case *days < 1 || *days > 200:
		return errors.New("-days must be from 1 to 200")
	case *light < 0 || *light > 24 || *light%2 != 0:
		return errors.New("-light must be an even number from 0 to 24")
	case !(*seed >= 0.001 && *seed <= 100):
		return errors.New("-seed must be from 0.001 to 100")
	case !(*rate >= 0 && *rate <= 100):
		return errors.New("-rate must be from 0 to 100")
	case !(*upkeep >= 0 && *upkeep <= 1):
		return errors.New("-upkeep must be from 0 to 1")
	}
	s := setting{*days, *light, *seed, *rate, *upkeep}
	account := s.grow()
	var total flow
	var worst, lightest int64
	first, lightestDay := account[0].before, 0
	lightest = first
	for i, d := range account {
		total.add(d.flow)
		worst = max(worst, max(d.gap(), -d.gap()))
		if d.after < lightest {
			lightest, lightestDay = d.after, i+1
		}
	}
	end := account[len(account)-1].after
	starved := len(account) < s.days
	// A plant can also starve on the last day.
	if !starved {
		last := s
		last.days++
		starved = len(last.grow()) == s.days
	}
	usedShare, darkShare := 0.0, 0.0
	if total.made > 0 {
		usedShare = float64(total.used()) / float64(total.made)
	}
	if total.used() > 0 {
		darkShare = float64(total.darkUsed) / float64(total.used())
	}

	if *out == "" {
		fmt.Fprintf(w, "The rule: %d g of carbon dioxide and %d g of water make %d g of sugar units and %d g of oxygen.\n",
			carbonDioxide.mass(), water.mass(), sugarUnit.mass(), oxygen.mass())
		fmt.Fprintf(w, "The bean after %d days with %d hours of light: from %.3g g of dry seed to %.3g g of dry plant.\n",
			len(account), s.light, grams(first, sugarUnit), grams(end, sugarUnit))
		fmt.Fprintf(w, "Leaves:      %.4g g of carbon dioxide and %.4g g of water in, %.4g g of sugar and %.4g g of oxygen out.\n",
			grams(total.made, carbonDioxide), grams(total.made, water), grams(total.made, sugarUnit), grams(total.made, oxygen))
		fmt.Fprintf(w, "Respiration: %.4g g of sugar and %.4g g of oxygen used, %.4g g of carbon dioxide and %.4g g of water given back; %.1f percent of it in the dark.\n",
			grams(total.used(), sugarUnit), grams(total.used(), oxygen), grams(total.used(), carbonDioxide), grams(total.used(), water), 100*darkShare)
		fmt.Fprintf(w, "The plant was lightest after day %d, with %.3g g. The largest gap in the account of a day is %d ng.\n",
			lightestDay, grams(lightest, sugarUnit), worst)
		if starved {
			fmt.Fprintf(w, "On day %d the plant had no sugar left for its upkeep, and the account ends.\n", len(account))
		}
		return nil
	}

	if err := os.MkdirAll(*out, 0o755); err != nil {
		return err
	}
	comment := fmt.Sprintf("# simulated from made-up numbers: go run ./P1/massbalance -days %d -light %d -seed %g -rate %g -upkeep %g -out P1/massbalance/out\n",
		s.days, s.light, s.seed, s.rate, s.upkeep)
	daily := [][]string{{"day", "co2_in_g", "water_in_g", "sugar_made_g", "oxygen_out_g", "sugar_respired_light_g", "sugar_respired_dark_g", "co2_back_g", "water_back_g", "oxygen_used_g", "dry_mass_g", "gap_ng"}}
	for i, d := range account {
		daily = append(daily, []string{strconv.Itoa(i + 1),
			num(grams(d.made, carbonDioxide)), num(grams(d.made, water)), num(grams(d.made, sugarUnit)), num(grams(d.made, oxygen)),
			num(grams(d.lightUsed, sugarUnit)), num(grams(d.darkUsed, sugarUnit)),
			num(grams(d.used(), carbonDioxide)), num(grams(d.used(), water)), num(grams(d.used(), oxygen)),
			num(grams(d.after, sugarUnit)), strconv.FormatInt(d.gap(), 10)})
	}
	shown := min(30, len(account))
	hourly := [][]string{{"day", "hour", "light", "co2_in_mg", "co2_back_mg", "co2_net_in_mg"}}
	for h, f := range account[shown-1].hours {
		in, back := 1000*grams(f.made, carbonDioxide), 1000*grams(f.used(), carbonDioxide)
		lit := "0"
		if s.lit(h) {
			lit = "1"
		}
		hourly = append(hourly, []string{strconv.Itoa(shown), strconv.Itoa(h), lit, num(in), num(back), num(in - back)})
	}
	for name, rows := range map[string][][]string{"daily.csv": daily, "hourly.csv": hourly} {
		if err := writeCSV(filepath.Join(*out, name), comment, rows); err != nil {
			return err
		}
	}
	return writeJSON(filepath.Join(*out, "summary.json"), map[string]any{
		"simulated": true, "made_up_numbers": true, "days": len(account), "hours_of_light": s.light, "starved": starved,
		"rule_g":     map[string]int64{"carbon_dioxide_in": carbonDioxide.mass(), "water_in": water.mass(), "sugar_units_out": sugarUnit.mass(), "oxygen_out": oxygen.mass()},
		"seed_dry_g": round(grams(first, sugarUnit)), "plant_dry_g": round(grams(end, sugarUnit)),
		"lightest_dry_g": round(grams(lightest, sugarUnit)), "lightest_after_day": lightestDay,
		"co2_in_g": round(grams(total.made, carbonDioxide)), "water_in_g": round(grams(total.made, water)),
		"sugar_made_g": round(grams(total.made, sugarUnit)), "oxygen_out_g": round(grams(total.made, oxygen)),
		"sugar_respired_g": round(grams(total.used(), sugarUnit)), "co2_back_g": round(grams(total.used(), carbonDioxide)),
		"water_back_g": round(grams(total.used(), water)), "oxygen_used_g": round(grams(total.used(), oxygen)),
		"respired_share_of_sugar_made": round(usedShare), "dark_share_of_respiration": round(darkShare),
		"largest_gap_of_a_day_ng": worst,
	})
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
