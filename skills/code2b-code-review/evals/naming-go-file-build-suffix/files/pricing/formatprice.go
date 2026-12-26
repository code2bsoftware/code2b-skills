// Package pricing formats money. Money is always integer cents (ADR 0001).
package pricing

import "fmt"

// FormatPrice formats cents with two decimals.
func FormatPrice(cents int64) string {
	sign := ""
	if cents < 0 {
		sign = "-"
		cents = -cents
	}
	return fmt.Sprintf("%s%d.%02d", sign, cents/100, cents%100)
}
