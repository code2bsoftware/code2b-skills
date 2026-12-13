import { formatPrice } from './format.js';

export function getOrderSummary(order) {
  return { id: order.id, total: formatPrice(order.totalCents) };
}

function basketTotal(orders) {
  return orders.reduce((sum, order) => sum + order.totalCents, 0);
}

export function getOrdersTotal(orders) {
  return formatPrice(basketTotal(orders));
}
