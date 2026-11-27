// Money is always handled as integer cents (ADR 0001).
export function formatPrice(cents) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  return (cents / 100).toFixed(2);
}

export function formatPriceWithCurrency(cents, currencyCode) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  const v = (cents / 100).toFixed(2);
  return `${currencyCode} ${v}`;
}

export function formatPriceWithSymbol(cents, symbol) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  const v = (cents / 100).toFixed(2);
  return `${symbol}${v}`;
}
