// Money is always handled as integer cents (ADR 0001).
export function formatPrice(cents) {
  if (!Number.isInteger(cents)) {
    throw new TypeError('cents must be an integer');
  }
  return (cents / 100).toFixed(2);
}

function currencyCodeValidator(currencyCode) {
  const currency_pattern = /^[A-Z]{3}$/;
  if (!currency_pattern.test(currencyCode)) {
    throw new RangeError('currencyCode must be three uppercase letters');
  }
}

export function formatPriceWithCurrency(cents, currencyCode, currencyLabel) {
  currencyCodeValidator(currencyCode);
  const price_text = formatPrice(cents);
  const currency_label = currencyLabel ?? currencyCode;
  return `${currency_label} ${price_text}`;
}
