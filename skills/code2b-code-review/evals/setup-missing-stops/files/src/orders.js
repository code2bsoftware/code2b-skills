import { formatPrice } from './format.js';

export function getOrderSummary(order) {
  return { id: order.id, total: formatPrice(order.totalCents) };
}
