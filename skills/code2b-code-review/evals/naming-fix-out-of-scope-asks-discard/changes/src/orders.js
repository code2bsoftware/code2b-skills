import { formatPrice } from './format.js';

export function getOrderSummary(orderRecord) {
  return { id: orderRecord.id, total: formatPrice(orderRecord.totalCents) };
}
