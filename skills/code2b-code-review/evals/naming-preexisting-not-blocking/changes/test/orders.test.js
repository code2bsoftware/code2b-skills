import { test } from 'node:test';
import assert from 'node:assert/strict';
import { getOrderSummary, getOrderLabel } from '../src/orders.js';

test('getOrderSummary returns id and formatted total', () => {
  assert.deepEqual(getOrderSummary({ id: 7, totalCents: 999 }), { id: 7, total: '9.99' });
});

test('getOrderLabel shows the order id and formatted total', () => {
  assert.equal(getOrderLabel({ id: 7, totalCents: 999 }), 'Order #7: 9.99');
  assert.equal(getOrderLabel({ id: 12, totalCents: 5 }), 'Order #12: 0.05');
});
