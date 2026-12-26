// Package auth checks customer credentials.
package auth

import "crypto/subtle"

// PersonalTokenAuth checks a customer's personal token.
type PersonalTokenAuth struct {
	Token string
}

// Verify reports whether candidate is the customer's token. An empty token never matches.
func (a PersonalTokenAuth) Verify(candidate string) bool {
	if a.Token == "" {
		return false
	}
	return subtle.ConstantTimeCompare([]byte(a.Token), []byte(candidate)) == 1
}
