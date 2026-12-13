import { test } from 'node:test';
import assert from 'node:assert/strict';
import { getOrderSummary, getOrdersTotal } from '../src/orders.js';

test('getOrderSummary returns id and formatted total', () => {
  assert.deepEqual(getOrderSummary({ id: 7, totalCents: 999 }), { id: 7, total: '9.99' });
});

test('getOrdersTotal sums and formats the order totals', () => {
  assert.equal(getOrdersTotal([{ id: 1, totalCents: 999 }, { id: 2, totalCents: 1 }]), '10.00');
});

test('getOrdersTotal is zero for no orders', () => {
  assert.equal(getOrdersTotal([]), '0.00');
});
