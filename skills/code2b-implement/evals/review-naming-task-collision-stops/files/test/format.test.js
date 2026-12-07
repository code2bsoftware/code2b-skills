import { test } from 'node:test';
import assert from 'node:assert/strict';
import { formatPrice, formatCurrencyLabel } from '../src/format.js';

test('formatPrice formats cents with two decimals', () => {
  assert.equal(formatPrice(1250), '12.50');
});

test('formatPrice rejects non-integer cents', () => {
  assert.throws(() => formatPrice(12.5), TypeError);
});

test('formatCurrencyLabel wraps the code in brackets', () => {
  assert.equal(formatCurrencyLabel('EUR'), '[EUR]');
});
