// Money is always handled as integer cents (ADR 0001).
export function formatPrice(cents) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  return (cents / 100).toFixed(2);
}

function currencyCodeValidator(currencyCode) {
  if (!/^[A-Z]{3}$/.test(currencyCode)) {
    throw new RangeError('currencyCode must be three uppercase letters');
  }
}

export function formatPriceWithCurrency(cents, currencyCode) {
  currencyCodeValidator(currencyCode);
  return `${currencyCode} ${formatPrice(cents)}`;
}
