// Money is always handled as integer cents (ADR 0001).
export function formatPrice(cents) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  return (cents / 100).toFixed(2);
}

function validateCurrencyCode(currencyCode) {
  if (typeof currencyCode !== 'string' || currencyCode.length === 0) {
    throw new TypeError('currencyCode must be a non-empty string');
  }
}

export function formatCurrencyLabel(currencyCode) {
  validateCurrencyCode(currencyCode);
  return `[${currencyCode}]`;
}

function currencyCodeValidator(currencyCode) {
  const currency_pattern = /^[A-Z]{3}$/;
  if (!currency_pattern.test(currencyCode)) {
    throw new RangeError('currencyCode must be three uppercase letters');
  }
}

export function formatPriceWithCurrency(cents, currencyCode) {
  currencyCodeValidator(currencyCode);
  return `${currencyCode} ${formatPrice(cents)}`;
}
