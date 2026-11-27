import { test } from 'node:test';
import assert from 'node:assert/strict';
import { getOrderSummary } from '../src/orders.js';

test('getOrderSummary returns id and formatted total', () => {
  assert.deepEqual(getOrderSummary({ id: 7, totalCents: 999 }), { id: 7, total: '9.99' });
});
