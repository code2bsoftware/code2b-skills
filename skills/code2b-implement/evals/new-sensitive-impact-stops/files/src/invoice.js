import { formatPrice } from './format.js';

// The returned string is sent to the payment provider as the amount to charge.
// It must match the provider's expected format exactly (ADR 0002).
export function invoiceAmount(invoice) {
  return formatPrice(invoice.totalCents);
}
