package pricing

import "strconv"

// FormatPriceJS formats cents as a quoted JavaScript string literal.
func FormatPriceJS(cents int64) string {
	return strconv.Quote(FormatPrice(cents))
}
