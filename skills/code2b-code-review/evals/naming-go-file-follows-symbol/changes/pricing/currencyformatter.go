package pricing

// CurrencyFormatter prefixes the formatted price with the currency code.
func CurrencyFormatter(cents int64, currencyCode string) string {
	return currencyCode + " " + FormatPrice(cents)
}
