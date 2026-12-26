<!-- code2b:pr-description:start -->
## Summary

```diff
 src/format.js
   formatPrice(cents)
+  formatPriceWithCurrency(cents, currencyCode)   # "EUR 12.50"
```

Adds a currency-code prefix for prices (DEMO-301).

## Evidence

- **Before:** `formatPriceWithCurrency` does not exist.
  **After:** `npm test` passes, with new tests for the prefix and for non-integer cents.

## Merge Danger

**Door:** two-way

**Blast Radius:** low
<!-- code2b:pr-description:end -->
