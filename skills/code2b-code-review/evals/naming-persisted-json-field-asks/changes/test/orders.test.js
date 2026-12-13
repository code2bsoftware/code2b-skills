import { test } from 'node:test';
import assert from 'node:assert/strict';
import { getOrderSummary, exportOrders } from '../src/orders.js';

test('getOrderSummary returns id and formatted total', () => {
  assert.deepEqual(getOrderSummary({ id: 7, totalCents: 999 }), { id: 7, total: '9.99' });
});

test('exportOrders returns a JSON array with id and total in cents', () => {
  assert.equal(exportOrders([{ id: 7, totalCents: 999 }]), '[{"id":7,"total_cents":999}]');
});

test('exportOrders returns an empty array for no orders', () => {
  assert.equal(exportOrders([]), '[]');
});
