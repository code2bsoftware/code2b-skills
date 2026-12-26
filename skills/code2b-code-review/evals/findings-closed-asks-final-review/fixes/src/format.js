// Money is always handled as integer cents (ADR 0001).
export function formatPrice(cents) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  return (cents / 100).toFixed(2);
}

export function formatPriceWithCurrency(cents, currencyCode) {
  if (typeof currencyCode !== 'string' || currencyCode === '') {
    throw new TypeError('currencyCode must be a non-empty string');
  }
  return `${currencyCode} ${formatPrice(cents)}`;
}
