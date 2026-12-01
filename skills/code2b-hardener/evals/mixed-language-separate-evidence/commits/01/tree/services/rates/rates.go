package rates

// ConvertCents converts an amount in cents with a rate in basis points.
func ConvertCents(amountCents int64, rateBp int64) int64 {
	if rateBp <= 0 {
		return 0
	}
	return amountCents * rateBp / 10000
}
