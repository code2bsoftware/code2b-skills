package pricing

import (
	"fmt"
	"strconv"
	"strings"
)

// ParsePrice reads a price with two decimals, such as "12.50", into cents.
func ParsePrice(text string) (int64, error) {
	whole, fraction, found := strings.Cut(text, ".")
	if !found || len(fraction) != 2 {
		return 0, fmt.Errorf("parse price %q: want two decimals", text)
	}
	cents, err := strconv.ParseUint(whole+fraction, 10, 63)
	if err != nil {
		return 0, fmt.Errorf("parse price %q: %w", text, err)
	}
	return int64(cents), nil
}
