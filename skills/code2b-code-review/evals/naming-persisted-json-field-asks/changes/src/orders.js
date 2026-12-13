import { formatPrice } from './format.js';

export function getOrderSummary(order) {
  return { id: order.id, total: formatPrice(order.totalCents) };
}

function exportRowBuilder(order) {
  return { id: order.id, total_cents: order.totalCents };
}

export function exportOrders(orders) {
  return JSON.stringify(orders.map(exportRowBuilder));
}
