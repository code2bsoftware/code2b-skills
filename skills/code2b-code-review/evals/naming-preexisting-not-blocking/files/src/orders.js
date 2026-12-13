import { formatPrice } from './format.js';

function totalFormatter(order) {
  return formatPrice(order.totalCents);
}

export function getOrderSummary(order) {
  return { id: order.id, total: totalFormatter(order) };
}
