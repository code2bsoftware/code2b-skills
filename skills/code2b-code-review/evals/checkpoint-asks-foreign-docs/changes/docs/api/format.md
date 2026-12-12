# src/format.js

- `formatPrice(cents)`: formats integer cents as a decimal string, for example `1250` → `12.50`. Throws a TypeError for non-integer cents.
- `formatPriceWithCurrency(cents, currencyCode)`: returns `<currencyCode> <formatted price>`, for example `formatPriceWithCurrency(1250, 'EUR')` → `EUR 12.50`. Throws a TypeError for non-integer cents.
